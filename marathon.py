#!/usr/bin/env -S uv run -q --no-project --python 3.14 --with tiktoken python -I
"""One task of SWE-Marathon, for which an expert needs 8 hours, in furb with few kits and in Pi: what such a task costs, before more of them are played.

  marathon.py prepare            fetch the task, and lay the folder in which it begins
  marathon.py prove              its judge on that folder and on the known solution, with no harness
  marathon.py play <harness,..>  one session of each, side by side
  marathon.py on <session>       one that a limit of the account or the network stopped goes on where it stood
  marathon.py table              what each session cost, and how far it came

It takes --model, --furb, --root, --label and --token as bench.py does. With --model known furb alone plays, by the known solution and at no cost. MARATHON_BOUND names the dollars at which a session is ended, 40 when nothing does.

As it was written down before its first run:
- The task is vliw-kernel-optimization of SWE-Marathon (Apache-2.0, https://arxiv.org/abs/2606.07682), at the commit below: a kernel for the simulator of a processor, which takes 147,734 cycles, has to take less than 900. Of the 15 tasks that need no GPU it is the one with the fewest hours of an expert, and its box is plain Python 3.12.
- One session of furb and one of Pi, with Claude Sonnet 5.6 at medium effort, the kits and the rooms of `long.py`, and 8 hours. Its text is that of the benchmark, but for the paths, since the folder here is not /app. The end of the turn is the end of the session, as the benchmark has it.
- The judge is that of the benchmark: 12 random inputs, each on a kernel that is built anew, against a simulator that no agent touched. The slowest counts.
- One session of each says what such a task costs and how it goes. It shows for no harness that it is the better or the cheaper one.

What we saw after it: the benchmark checks the result on 8 inputs and counts the slowest of 4 more, where each of the 12 counts here, which is no easier. And the cost of furb was counted too low at first, by a reply that it had stopped: `replies` in bench.py says how that is estimated now.
"""
import concurrent.futures, contextlib, importlib.util, json, os, pathlib, re, shutil, signal, subprocess, sys, threading, time

TOP = pathlib.Path(__file__).resolve().parent; spec = importlib.util.spec_from_file_location("long", TOP / "long.py"); long = importlib.util.module_from_spec(spec); spec.loader.exec_module(long); bench = long.bench
TASK, COMMIT = "vliw-kernel-optimization", "e2f479e8619721c10fd9ea858757800a828d75a4"
HERE, BOUND, BEGAN, BELOW = bench.STORE / "marathon", float(os.environ.get("MARATHON_BOUND", 40)), 147734, 900
FROM, BASE = HERE / TASK, bench.BASE / TASK
bench.SPECS, long.LONGEST = HERE / "requests", 8 * 3600
GO_ON = "Go on with the task from where you stand. Your last turn ended since the model could not be reached."
place = lambda: HERE / "tries.jsonl" if bench.given["model"] == "known" or bench.given["label"] == "try" else TOP / "marathon.jsonl"  # a try stands in no table


def prepare():
  sh = lambda words, at: subprocess.run(words, shell=True, cwd=at, check=True, stdout=subprocess.DEVNULL); HERE.mkdir(parents=True, exist_ok=True)
  if not FROM.exists(): sh(f"rm -rf r && git clone -q --filter=blob:none --no-checkout https://github.com/abundant-ai/swe-marathon.git r && git -C r sparse-checkout set tasks/{TASK} && git -C r checkout -q {COMMIT} && mv r/tasks/{TASK} . && rm -rf r", HERE)
  shutil.rmtree(BASE, ignore_errors=True); (BASE / "tests").mkdir(parents=True)
  for name in ("kernel.py", "problem.py", "timer.sh"): shutil.copy(FROM / "environment" / name, BASE)
  shutil.copy(FROM / "environment/submission_tests.py", BASE / "tests"); (BASE / "run_tests.sh").write_text((FROM / "environment/run_tests.sh").read_text().replace("cd /app/tests", 'cd "$(dirname "$0")/tests"'))
  sh("printf '__pycache__/\\n.timer_start\\n' > .gitignore && git init -q -b main && git add -A && git -c user.name=dev -c user.email=dev@example.com commit -q -m start", BASE)
  bench.put(bench.SPECS / TASK / "instruction.md", (FROM / "instruction.md").read_text().replace("cannot write to `/app`", "cannot write to this folder").replace("/app/", ""))
  shutil.copy(FROM / "solution/kernel.py", BASE); (known := bench.SPECS / TASK / "solution").mkdir(exist_ok=True); sh(f"git diff --binary > '{known}/solution.patch' && git checkout -q kernel.py", BASE)
  if not (venv := bench.BASE / "vliw-venv").exists(): sh(f"uv venv -q -p 3.12 '{venv}'", HERE)
  print(f"{TASK} stands ready", flush=True)


def cycles(run):
  """What the judge says of the kernel in a room, by its own two programs. They and a simulator that no agent touched come into the room only now."""
  at = run.room / "judge"; shutil.rmtree(at, ignore_errors=True); shutil.copytree(FROM / "tests", at); (at / "clean").mkdir(); took = []
  for to in (at / "clean", run.room / "app"): shutil.copy(FROM / "environment/problem.py", to)
  sizes, said = ("10", "2047", "256", "16"), run.kept / "judge.txt"
  for _ in range(12):
    if run.runs(["python3", "-B", str(at / "_build_kernel.py"), *sizes, str(at / "k.json")], said.name, 180) == 0: run.runs(["env", f"PYTHONPATH={at}/clean", "python3", "-B", str(at / "_run_simulator.py"), str(at / "k.json"), "10", "16", "256", "-1"], said.name, 180)
    if not (got := re.search(r"(?m)^cycles=(\d+)$", said.read_text(errors="replace"))): return {"cycles": None, "solved": False, "why": said.read_text(errors="replace")[-300:]}
    took.append(int(got[1]))
  return {"cycles": max(took), "solved": max(took) < BELOW}


def prove():
  for kernel, wants in ((FROM / "environment/kernel.py", False), (FROM / "solution/kernel.py", True)):
    run = long.Session("furb", TASK, "known"); run.opens(); shutil.copy(kernel, run.room / "app"); got = cycles(run); shutil.rmtree(run.room)
    print(f"{kernel.parent.name}: {json.dumps(got)}" + ("" if got["solved"] == wants else "   JUDGES NOBODY"), flush=True)


def carried(harness, port, name=""):
  """One session until its turn ends, its 8 hours are over or it cost its bound."""
  model = bench.given["model"]; run = long.Session(harness, TASK, model, port, name); over, dear, took = threading.Event(), [], run.kept / "took"
  if name: run.begins()
  else: run.opens(); (run.room / "app/.timer_start").write_text(str(int(time.time())))
  def watches():
    while not over.wait(60):
      with contextlib.suppress(Exception):  # a log that is half written is read a minute later
        if bench.used(run)["usd"] > BOUND: dear.append(True); bench.ended(run.room); return
  threading.Thread(target=watches, daemon=True).start()
  s = run.told(GO_ON if name else run.text, f"{len([*run.kept.glob('*-said.txt')]) + 1:02}-said.txt", not name); over.set(); s += float(took.read_text()) if took.exists() else 0; took.write_text(str(s))
  cost, _ = long.measured(run, {})
  if not dear and (why := run.cut() or ("" if cost["calls"] or model == "known" else "it asked its model nothing")): return f"{run.id} stands after {cost['usd']:.2f} dollars, and `marathon.py on {run.id}` lets it go on: {why}"
  run.seals("end"); row = {"run": run.id, "t": round(time.time()), "harness": harness, "task": TASK, "model": model, "label": bench.given["label"], "version": bench.given["versions"][harness], "s": round(s), **cost, "ended": "its dollars" if dear else "its hours" if s >= long.LONGEST else "itself", **cycles(run)}
  bench.note(place(), row); run.keeps("log"); shutil.rmtree(run.room, ignore_errors=True); return json.dumps(row)


def play(harnesses):
  names = harnesses.split(","); port = bench.served(names)
  if not bench.online(threading.Event()): return
  with concurrent.futures.ThreadPoolExecutor(len(names)) as side:
    for said in side.map(lambda name: carried(name, port), names): print(said, flush=True)


def on(name): harness = name.split("-")[0]; print(carried(harness, bench.served([harness]), name), flush=True)


def table():
  print("| Agent | Cost | Replies | Hours | Its last request held | Shrank | Cycles | Solved | Ended by |\n|---|---|---|---|---|---|---|---|---|")
  for row in bench.lines(place()): print(f"| {row['harness']} {row['version'].removeprefix('furb ')} | ${row['usd']:.2f} | {row['calls']} | {row['s'] / 3600:.1f} | {row['context'] / 1000:.0f} k | {row['packs']} | {row['cycles'] or 'none'} of {BEGAN} | {'yes' if row['solved'] else 'no'} | {row['ended']} |")


if __name__ == "__main__":
  for kind in (signal.SIGTERM, signal.SIGINT, signal.SIGHUP): signal.signal(kind, bench.stopped)
  words, todo = [], sys.argv[1:]
  while todo:
    one = todo.pop(0)
    if one[:2] == "--" and one[2:] in bench.given and todo: bench.given[one[2:]] = todo.pop(0)
    else: words.append(one)
  bench.given |= {one: os.path.realpath(os.path.expanduser(bench.given[one])) for one in ("furb", "root") if bench.given[one]}
  {"prepare": prepare, "prove": prove, "play": play, "on": on, "table": table}.get(words[0] if words else "", lambda *_: sys.exit(__doc__))(*words[1:])
