#!/usr/bin/env python3
"""furb on the tasks of the Harness Leaderboard, whose runs of 28 other harnesses are public: https://huggingface.co/spaces/harness-hub/harness-leaderboard

  board.py go <way> [task,..|first|rest] [--machines 8] [--tries 1] [--beside 2] [--furb v0.6.0] [--bound 0]   deals the tasks to machines of GitHub, and prints the run
  board.py take <run>                                                                                brings what a run of GitHub gave into board/<run>
  board.py table <run,..>                                                                            judges these runs of furb and of Pi by the plan below, and the first 20 tasks of furb alone by what ends the round there
  board.py play <way> <task,..> ..                                                                    what each machine does: it needs Docker, Harbor and x86

A way is `oracle`, the known solution by Harbor itself, `nop`, which does nothing, `furb`, `pi`, or `known-furb` and `known-pi`: the harness itself, whose model is this file and lays the known solution, at no cost.
A real model is asked only with a --bound above 0, the dollars of all machines together, and the key OPENROUTER_API_KEY in the secrets of the repository. The meter alone holds it: a box knows the address of the meter and nothing else.

What is the same as on the board: the tasks, their commits, their boxes with processors, memory and time, the model with its host, its effort, its window and its longest reply, and the price of a token. A new trial takes the place of one that the machine or the network ended, and of no other.
What is not: the machines, so no seconds are compared but beside the control, which is Pi in the version of the board.
All 195 tasks count. On 29 December 2026 the known solution passed 192 of them in these boxes. Those of build-cython-ext, mcmc-sampling-stan and protein-assembly fetch what has changed since, but their judges still run, and agents of the board solved each. Where nothing was done, the judge passed none of the 195.

The plan, as it was written down before the first run with a real model:
- What others measured is not paid again. On our host of the model, deepinfra, Pi has 402 tries with a verdict at 163 of the tasks, from 20 October to 21 November 2026. furb plays these 163 twice, and Pi 60 of them once in the same hours, drawn by chance, as the control. At the price of Pi that takes 18 dollars by the list of the board, and some 20 as the host bills it, and the bound is 25.
- Ten tasks come before it, by furb alone, to see that it works here with a real model. They stand in no table. What they teach may still change furb, and from then on it is one release, v0.6.0.
- Behind these ten, on 1 January 2027 from 14:00 on, furb practises on 20 of the 163, those of PRACTISED, and once more on gcode-to-text of the ten. They are the first 20 by the sha256 of their names, and none of the 20 with which the round begins. What they teach is repaired where it hurts any work, and nothing is changed for one task. They count in the round as all others, and its result is told with them and without them.
- What is on in furb: of the kits of its release those for what Pi has in itself, which are providers, rules, images and compact, and no other, so this is not quite the furb of a first start. Nothing of a person is there. furb shortens its past at 629,000 tokens, and the longest of the ten tasks had 160,000. on.txt of each trial shows all of it.
- The round begins with 20 of the 163, drawn by chance, which count in it as all others. It ends there when the interval of the dollars of furb over those of Pi on the board lies above 1 already, or when at their price the whole would pass the bound. Then that is told as its result.
- The control says whether the public tries hold here: the dollars of Pi here over those of Pi there, and what it solves more. By the spread of those tries it is sharp to 14 percent. Tries on another host count nowhere, since the same harness cost 1.20 times as much [1.11 1.29] at the same task of DeepSWE on one of them as on ours.
- First question: does furb cost less? Its dollars here over those of Pi there, over all tries, by the mean over the tasks of what the logs differ, divided by the control, whose 95 % interval widens its own. It HOLDS when that interval lies below 1, is REFUTED when it lies above, and is NOT SHOWN else. By the spread of the tries it leaves 16 percent to each side.
- Second question: does furb solve no fewer? It is REFUTED when the interval of what furb here solves more than Pi there, in points of 100, lies below 0, HOLDS when it lies above -8, and is NOT SHOWN else, or when Pi here solves another share than there. This leaves 5 points to each side.
- A try that the clock of its task cut has the dollars of a part of the work, and furb and Pi are not cut at the same place. So a second row, which decides nothing, leaves out each task where the clock cut a try of either side.
- Where the first is NOT SHOWN, more tries of Pi make it sharper, 3 dollars for 60 tasks: that is said with the result, and not played in silence.
- It says nothing of minutes, of other models or of long work.
"""
import argparse, base64, collections, concurrent.futures, csv, datetime, gzip, http.server, io, json, math, os, pathlib, random, re, shutil, statistics, subprocess, sys, tarfile, threading, time, urllib.error, urllib.request

TOP = pathlib.Path(__file__).resolve().parent
STORE = pathlib.Path(os.environ.get("BOARD_STORE", TOP / "board"))
SETS = {  # each set at the commit of the board, and what the board left out: tasks whose judge it could not trust, and two that need a processor in the processor
  "deepswe": ("https://github.com/datacurve-ai/deep-swe.git", "0b9fabbb63b9104d678fe965e1632f2dd9eaa2ea", "helm-unified-manifest-stream vulture-persistent-analysis-cache langchain-request-coalescing narwhals-rolling-window-suite skrub-duration-encoding"),
  "terminal": ("https://github.com/harbor-framework/terminal-bench-2-1.git", "d49e28f1e4ddd13d289e85a5f312a66750951932", "qemu-startup qemu-alpine-ssh"),
}
MODEL, HOST, EFFORT, WINDOW, LONGEST = "deepseek/deepseek-v4.1-flash", "deepinfra/fp8", "low", 1048576, 393216
PRICE = (0.13, 0.002, 0.59)  # dollars for a million tokens as the board counts them: new, from the cache, written. public() holds it against the board
PRACTISED = {*"build-pmars regex-log password-recovery extract-elf numba-stencil-boundary-modes sqlite-db-truncate vulnerable-secret fastapi-deprecation-response-headers feal-differential-cryptanalysis headless-terminal hf-model-inference pytorch-model-recovery fastapi-implicit-head-options claude-code-by-agents-recursive-delegation testem-bail-on-test-failure psd-tools-blend-range-api sparql-university feal-linear-cryptanalysis gpt2-codegolf adaptive-rejection-sampler".split()}  # played before the round, so its result is told without them too
GATE = "172.17.0.1"  # the machine, as each box of Docker sees it
PI, BEFORE = "1.2.0", "2026-11-21"  # the Pi of the board, with the packages of the day of its last runs
LOCK = threading.Lock()


def dollars(read, cached, written): return ((read - cached) * PRICE[0] + cached * PRICE[1] + written * PRICE[2]) / 1e6
def sh(*words, **more): return subprocess.run([str(word) for word in words], text=True, **{"capture_output": True, **more})
def note(name, row):
  with LOCK, open(STORE / name, "a") as file: file.write(json.dumps(row) + "\n")


def tasks():
  """Each task of the board by its name: its folder."""
  found = {}
  for name, (source, commit, without) in SETS.items():
    at = STORE / name
    if not (at / "tasks").exists():
      at.mkdir(parents=True, exist_ok=True)
      for words in ("init", "-q"), ("fetch", "-q", "--depth", "1", source, commit), ("checkout", "-q", "FETCH_HEAD"): sh("git", "-C", at, *words, check=True)
    found.update({one.parent.name: one.parent for one in sorted(at.glob("tasks/*/task.toml")) if one.parent.name not in without.split()})
  return found


def clock():
  """The seconds that each task gives its agent."""
  return {name: float(re.search(r"\[agent\][^\[]*?timeout_sec = ([\d.]+)", (at / "task.toml").read_text())[1]) for name, at in tasks().items()}


def known(harness, task, asked):
  """What the model of a known way says at its n-th reply: it lays the folder of the known solution where Harbor puts it, runs it, and ends."""
  file = io.BytesIO()
  with tarfile.open(fileobj=file, mode="w:gz") as tar: tar.add(tasks()[task] / "solution", "solution")
  packed, runs = base64.b64encode(file.getvalue()).decode(), "tar xzf - -C /; export DEBIAN_FRONTEND=noninteractive; bash /solution/solve.sh"
  if harness == "furb": return [("python", {"program": f"print(await bash('echo $PATH; id; command -v python python3 pip node go cargo git; base64 -d | {runs}', stdin={packed!r}, timeout=11000, ok=None))\n[answer('It is done', id) for id in [*asks]]\n"})][asked:] or [("python", {"program": "[answer('It is done', id) for id in [*asks]]"})]
  return [("write", {"path": "/tmp/known.b64", "content": packed}), ("bash", {"command": f"echo $PATH; id; command -v python python3 pip node go cargo git; base64 -d /tmp/known.b64 | {runs}"})][asked:]


class Meter(http.server.BaseHTTPRequestHandler):
  """Stands between the boxes and the model at /<trial>/v1. It gives each harness the same model, host and effort, counts what each reply took, and lets nothing through above the bound."""
  protocol_version, way, bound, spent, count = "HTTP/1.1", "", 0, 0, collections.Counter()
  def log_message(self, *_): pass

  def says(self, status, value):
    data = json.dumps(value).encode(); self.send_response(status); self.send_header("Content-Type", "application/json"); self.send_header("Content-Length", str(len(data))); self.end_headers(); self.wfile.write(data)

  def do_GET(self):
    if not self.path.endswith("/v1/models"): return self.says(404, {"error": {"message": "only /models and /chat/completions are here"}})
    self.says(200, {"data": [{"id": MODEL, "name": MODEL, "context_length": WINDOW, "top_provider": {"context_length": WINDOW, "max_completion_tokens": LONGEST}, "architecture": {"input_modalities": ["text", "image"]}, "supported_parameters": ["reasoning", "tools", "tool_choice"],
      "pricing": dict(zip(("prompt", "input_cache_read", "completion"), (f"{one / 1e6:.10f}" for one in PRICE)))}]})

  def streams(self, chunks):
    self.send_response(200); self.send_header("Content-Type", "text/event-stream"); self.send_header("Connection", "close"); self.end_headers()
    for chunk in chunks: self.wfile.write(chunk); self.wfile.flush()
    self.close_connection = True

  def do_POST(self):
    trial, body = self.path.split("/")[1], json.loads(self.rfile.read(int(self.headers["Content-Length"])))
    if not self.path.endswith("/v1/chat/completions"): return self.says(404, {"error": {"message": "only /models and /chat/completions are here"}})
    with LOCK: asked = self.count[trial]; self.count[trial] += 1
    if Meter.way.startswith("known"):
      calls = known(Meter.way.removeprefix("known-"), trial.rsplit(".", 2)[0], asked)[:1]  # a task can have a dot in its name
      delta = {"role": "assistant", "content": None, "tool_calls": [{"index": 0, "id": f"call_{asked}", "type": "function", "function": {"name": name, "arguments": json.dumps(given)}} for name, given in calls]} if calls else {"role": "assistant", "content": "It is done."}
      note("calls.jsonl", {"trial": trial, "t": time.time(), "said": calls[0][0] if calls else "the end", "asked": {key: value for key, value in body.items() if key not in ("messages", "tools")}, "letters": len(json.dumps(body["messages"]))})
      base = {"id": f"known-{asked}", "object": "chat.completion.chunk", "created": int(time.time()), "model": MODEL}
      return self.streams([b"data: " + json.dumps({**base, "choices": [{"index": 0, "delta": delta, "finish_reason": None}]}).encode() + b"\n\n",
        b"data: " + json.dumps({**base, "choices": [{"index": 0, "delta": {}, "finish_reason": "tool_calls" if calls else "stop"}], "usage": {"prompt_tokens": 1, "completion_tokens": 1, "total_tokens": 2}}).encode() + b"\n\n", b"data: [DONE]\n\n"])
    if Meter.spent >= Meter.bound: return self.says(402, {"error": {"message": f"the bound of this machine, {Meter.bound} dollars, is reached"}})
    body.update(model=MODEL, provider={"order": [HOST], "allow_fallbacks": False}, reasoning={"effort": EFFORT}, usage={"include": True}); body.pop("reasoning_effort", 0); body.pop("stream_options", 0)
    row = {"trial": trial, "t": time.time(), "status": 0}
    try:
      with urllib.request.urlopen(urllib.request.Request("https://openrouter.ai/api/v1/chat/completions", json.dumps(body).encode(), {"Content-Type": "application/json", "Authorization": "Bearer " + Meter.key}), timeout=900) as answer:
        row["status"] = answer.status
        def heard():
          for line in answer:
            row.setdefault("first", round(time.time() - row["t"], 3))
            if line.startswith(b"data: {"):
              said = json.loads(line[6:]); used = said.get("usage"); row["host"] = said.get("provider") or row.get("host")
              row["why"] = next((one["finish_reason"] for one in said.get("choices") or [] if one.get("finish_reason")), row.get("why"))
              if used: row.update(input=used["prompt_tokens"], cached=(used.get("prompt_tokens_details") or {}).get("cached_tokens") or 0, output=used["completion_tokens"], thought=(used.get("completion_tokens_details") or {}).get("reasoning_tokens") or 0, billed=used.get("cost"))
              if said.get("error"): row["error"] = said["error"]
            yield line
        self.streams(heard())
    except urllib.error.HTTPError as no: row["status"] = no.code; data = no.read(); row["error"] = data.decode(errors="replace")[:500]; self.says(no.code, {"error": {"message": row["error"], "code": no.code}})
    except OSError as no:  # the harness let its reply go, or the host did
      row["error"] = repr(no)
      if not row["status"]: self.says(502, {"error": {"message": row["error"]}})
    finally:
      row["took"] = round(time.time() - row["t"], 3); row["usd"] = dollars(row.get("input", 0), row.get("cached", 0), row.get("output", 0))
      with LOCK: Meter.spent += row.get("billed") or row["usd"]
      note("calls.jsonl", row)


def paid(bound):
  """The key, once OpenRouter says for nothing that it takes it and that this much is left on it: else no box is built."""
  key = os.environ.get("OPENROUTER_API_KEY", "").strip()  # a line end that came along with it is no header
  if not key: sys.exit("no OPENROUTER_API_KEY in the secrets of uael/furb-bench. Its person sets one: gh secret set OPENROUTER_API_KEY -R uael/furb-bench")
  try: left = json.load(urllib.request.urlopen(urllib.request.Request("https://openrouter.ai/api/v1/key", headers={"Authorization": "Bearer " + key}), timeout=60))["data"]["limit_remaining"]
  except urllib.error.HTTPError as no: sys.exit(f"OpenRouter does not take the key in the secrets: {no.code}")
  if left is not None and left < bound: sys.exit(f"the key has {left:.2f} dollars left below its limit, and this machine may take {bound:.2f}")
  print("the key holds,", "with no limit" if left is None else f"{left:.2f} dollars are left on it", flush=True)
  return key


def play(way, names, tries, beside, bound):
  """Each task so many times, some beside each other, and a row for each with the verdict of its judge."""
  Meter.way, Meter.bound, Meter.key = way, bound, way in ("furb", "pi") and paid(bound); all_ = tasks(); STORE.mkdir(exist_ok=True)
  server = http.server.ThreadingHTTPServer(("0.0.0.0", 0), Meter); server.daemon_threads = True; threading.Thread(target=server.serve_forever, daemon=True).start()
  harness = way.removeprefix("known-")

  def one(name, n):
    trial, began = f"{name}.{way}.{n}", time.time()
    url = f"http://{GATE}:{server.server_port}/{trial}/v1"
    words = {"furb": ["boxes:Furb", "--model", MODEL], "pi": ["boxes:Pi", "--model", "openai/" + MODEL, "--base-url", url, "--api-key-name", "BOARD_KEY", "--ak", "version=" + PI, "--ak", "model_api=openai-completions", "--ak", "thinking=" + EFFORT, "--ak", f"context_window={WINDOW}", "--ak", f"max_output_tokens={LONGEST}", "--ae", f"npm_config_before={BEFORE}"]}.get(harness, [harness])
    env = {key: value for key, value in os.environ.items() if key != "OPENROUTER_API_KEY"} | {"PYTHONPATH": str(TOP), "BOARD_URL": url, "BOARD_KEY": "none", "BOARD_MODEL": MODEL, "BOARD_EFFORT": EFFORT}
    said = sh("harbor", "run", "-p", all_[name], "-o", STORE / "jobs", "--job-name", trial, "-n", 1, "-q", "-y", "--skip-credential-checks", "--agent-setup-timeout-multiplier", 3, "--environment-build-timeout-multiplier", 3, "--allow-agent-host", GATE, "--agent", *words, env=env)
    (STORE / "jobs" / trial).mkdir(parents=True, exist_ok=True); (STORE / "jobs" / trial / "said.txt").write_text(said.stdout + said.stderr)
    row = {"task": name, "set": all_[name].parent.parent.name, "way": way, "try": n, "wall": round(time.time() - began), "reward": None}
    for path in (STORE / "jobs" / trial).glob("*/result.json"):
      got = json.loads(path.read_text()); part = lambda key: (lambda at: at.get("started_at") and at.get("finished_at") and round((when(at["finished_at"]) - when(at["started_at"])), 1))(got.get(key) or {})
      row.update(reward=((got.get("verifier_result") or {}).get("rewards") or {}).get("reward"), setup=part("agent_setup"), seconds=part("agent_execution"), judge=part("verifier"), no=(got.get("exception_info") or {}).get("exception_type"), why=((got.get("exception_info") or {}).get("exception_message") or "")[-300:])
    calls = [call for call in map(json.loads, open(STORE / "calls.jsonl"))] if (STORE / "calls.jsonl").exists() else []
    mine = [call for call in calls if call["trial"] == trial]
    row.update(calls=len(mine), **{key: sum(call.get(key) or 0 for call in mine) for key in ("input", "cached", "output", "usd", "billed")})
    image = re.search(r'^docker_image = "(.+)"', (all_[name] / "task.toml").read_text(), re.M)
    if n == tries: sh("docker", "image", "rm", "-f", image[1]); sh("docker", "image", "prune", "-f"); sh("docker", "builder", "prune", "-f")
    note("rows.jsonl", row); print(json.dumps(row), f"{shutil.disk_usage('/').free >> 30} GB free", flush=True)
    return row

  with concurrent.futures.ThreadPoolExecutor(beside) as pool: rows = list(pool.map(lambda name: [one(name, n) for n in range(1, tries + 1)], names))
  print(f"{sum(row['reward'] == 1 for some in rows for row in some)} of {sum(map(len, rows))} solved")


def public(host=""):
  """What each harness of the board did with this model at this effort, on this host or on all: for each task its tries, each as whether it solved the task, its dollars, and last whether the clock of the task cut it. The board takes out a try that a machine ended, and so three are left."""
  if not (at := STORE / "trials.csv.gz").exists(): STORE.mkdir(exist_ok=True); urllib.request.urlretrieve("https://huggingface.co/buckets/harness-hub/harness-leaderboard/resolve/results/trials.csv.gz", at)
  found, off, most = collections.defaultdict(lambda: collections.defaultdict(list)), [], clock()
  for row in csv.DictReader(gzip.open(at, "rt")):
    if row["model"].lower().endswith(MODEL.split("/")[1]) and row["effort"] == EFFORT and row["provider"].startswith(host) and row["verdict"] in ("pass", "fail"):
      paid = float(row["cost_usd"] or 0); found[row["harness"]][row["task"]].append((row["verdict"] == "pass", paid, float(row["agent_s"] or 0) >= most.get(row["task"], math.inf)))
      if paid and row["harness"] == "pi" and row["provider"] == HOST.partition("/")[0]: off.append(abs(dollars(*(float(row[key + "_tokens"]) for key in ("input", "cached", "output"))) / paid - 1))
  if not off and not host or off and statistics.median(off) > .01: sys.exit(f"PRICE is not the list of the board: its dollars for Pi differ by {statistics.median(off or [1]):.0%}")
  return found


def planned():
  """What Pi did on our host, at the tasks that furb plays, those that Pi plays here as the control, and those with which furb begins."""
  there = public(HOST.partition("/")[0])["pi"]
  return there, sorted(random.Random(195).sample(sorted(there), 60)), sorted(random.Random(20).sample(sorted(there), 20))


def ours(runs):
  """The same of what our own runs gave, each harness by its way. A try with no verdict was ended by the machine, and one more was played for it."""
  found, most = collections.defaultdict(lambda: collections.defaultdict(list)), clock()
  for path in (path for run in runs for path in sorted((STORE / run).glob("share-*/share.tgz"))):
    with tarfile.open(path) as tar:
      for row in map(json.loads, tar.extractfile("rows.jsonl") if "rows.jsonl" in tar.getnames() else ()):
        if row["reward"] is not None: found[row["way"]][row["task"]].append((row["reward"] >= 1, dollars(row["input"], row["cached"], row["output"]), row["billed"], (row.get("seconds") or 0) >= most[row["task"]]))
  return found


def ends(values):
  """Their mean with the ends of its 95 % interval, by the t of so many values."""
  free, z = len(values) - 1, 1.96
  half = (z + (z**3 + z) / 4 / free + (5 * z**5 + 16 * z**3 + 3 * z) / 96 / free**2) * statistics.stdev(values) / math.sqrt(len(values))
  return [statistics.mean(values) + side * half for side in (0, -1, 1)]


def against(one, other):
  """Two harnesses on the tasks that both played: how many points more the first solves, and its dollars over those of the other. A task counts once, whatever its tries. Dollars go by the mean of the logs of the tries, since the log of a mean of three lies above that of one."""
  both, of = sorted(one.keys() & other.keys()), lambda tries, what: statistics.mean(map(what, tries))
  solved = lambda row: 100 * row[0]
  paid = [task for task in both if all(row[1] > 0 for row in one[task] + other[task])]
  logs = ends([of(one[task], lambda row: math.log(row[1])) - of(other[task], lambda row: math.log(row[1])) for task in paid])
  return ends([of(one[task], solved) - of(other[task], solved) for task in both]), [math.exp(end) for end in logs], len(both), len(paid)


def begun(own, there, control, first, bound=25):
  """Whether the round goes on behind its first tasks."""
  if len(own.keys() & {*first}) < 2: sys.exit("these runs hold no two of the first tasks with a verdict. `board.py go furb first --tries 2` plays them")
  ratio, price = against({task: own[task] for task in first if task in own}, there)[1], lambda tasks: sum(statistics.mean(row[1] for row in there[task]) for task in tasks)
  tries = [row for rows in own.values() for row in rows]
  whole = (ratio[0] * 2 * price(there) + price(control)) * sum(row[2] for row in tries) / sum(row[1] for row in tries)  # the bound holds what is billed, and the first tasks can be cheaper ones than the rest
  print(f"furb on {len(own)} tasks, dollars {ratio[0]:.2f} [{ratio[1]:.2f} {ratio[2]:.2f}] of those of Pi on the board, and the whole would be billed ${whole:.2f}. The first tasks lack: {' '.join(task for task in first if len(own.get(task, ())) < 2) or 'nothing'}")
  print("the round", "ENDS here" if ratio[1] > 1 or whole > bound else "goes on")


def table(runs):
  """The plan of the head, judged on these runs, and beside it where the board has the others."""
  own, all_, (there, control, first) = ours(runs), public(), planned()
  if [*own] == ["furb"]: return begun(own["furb"], there, control, first)
  if missing := [way for way in ("furb", "pi") if len(own[way]) < 2]: sys.exit(f"these runs hold no two tasks with a verdict of {' and of '.join(missing)}. `board.py take <run>` brings one")
  def told(what, one, two):
    points, dollars, count, paid = against(one, two)
    print(f"{what}: {points[0]:+.1f} points [{points[1]:+.1f} {points[2]:+.1f}] on {count} tasks, dollars {dollars[0]:.2f} [{dollars[1]:.2f} {dollars[2]:.2f}] on {paid}")
    return points, dollars
  for way, names, most in ("furb", there, 2), ("pi", control, 1):
    tries = [row for rows in own[way].values() for row in rows]
    print(f"{way}: {sum(row[0] for row in tries)} of {len(tries)} solved for ${sum(row[1] for row in tries):.2f}. The plan lacks: {' '.join(task for task in sorted(names) if len(own[way].get(task, ())) < most) or 'nothing'}")
  same, drift = told("Pi here beside Pi on the board, both on our host, the control", {task: own["pi"][task] for task in control if task in own["pi"]}, there)
  points, dollars = told("furb here beside Pi on the board, both on our host", own["furb"], there)
  told("the same without the tasks on which furb practised", {task: tries for task, tries in own["furb"].items() if task not in PRACTISED}, there)
  told("the same without the tasks where the clock cut a try of either", *({task: tries for task, tries in rows.items() if not any(row[-1] for row in own["furb"].get(task, []) + there.get(task, []))} for rows in (own["furb"], there)))
  middle, half = math.log(dollars[0] / drift[0]), math.hypot(*(math.log(one[2] / one[0]) for one in (dollars, drift)))
  true = [math.exp(middle + side * half) for side in (0, -1, 1)]
  print(f"furb costs less: {'HOLDS' if true[2] < 1 else 'is REFUTED' if true[1] > 1 else 'is NOT SHOWN'}, {true[0]:.2f} [{true[1]:.2f} {true[2]:.2f}] of the dollars of Pi, by the control")
  print("furb solves no fewer:", "is NOT SHOWN, since Pi solves another share here than there" if same[1] > 0 or same[2] < 0 else "is REFUTED" if points[2] < 0 else "HOLDS" if points[1] > -8 else "is NOT SHOWN")
  for name, tasks in sorted(all_.items()): name != "pi" and told(f"  {name} beside Pi, both on the board", tasks, all_["pi"])


def when(text): return datetime.datetime.fromisoformat(text).timestamp()


def main():
  parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
  parser.add_argument("do", choices=("go", "take", "table", "play")); parser.add_argument("what"); parser.add_argument("names", nargs="?", default="")
  for name, kind, value in ("machines", int, 8), ("tries", int, 1), ("beside", int, 2), ("furb", str, "v0.6.0"), ("bound", float, 0): parser.add_argument("--" + name, type=kind, default=value)
  given = parser.parse_args(); names = given.names.split(",") if given.names else []
  if given.do == "take": return print(sh("gh", "run", "download", given.what, "-R", "uael/furb-bench", "-D", STORE / given.what, check=True).stdout, STORE / given.what)
  if given.do == "table": return table(given.what.split(","))
  if given.do == "play": return play(given.what, names, given.tries, given.beside, given.bound)
  compile((TOP / "boxes.py").read_text(), "boxes.py", "exec")  # a slip there ends each box within seconds, and costs all machines
  all_ = tasks()
  if names in (["first"], ["rest"]): there, _, first = planned(); names = first if names == ["first"] else sorted({*there} - {*first})
  if wrong := set(names) - set(all_): sys.exit(f"no tasks of the board: {', '.join(sorted(wrong))}")
  if given.what in ("furb", "pi") and not given.bound: sys.exit("a real model needs --bound, the dollars that all machines together may take")
  most = clock()
  order = sorted(names or (planned()[given.what == "pi"] if given.what in ("furb", "pi") else all_), key=lambda name: (all_[name].parent.parent.name, -most[name], name)); shares = [",".join(order[n::given.machines]) for n in range(min(given.machines, len(order)))]
  sh("gh", "workflow", "run", "board.yml", "-R", "uael/furb-bench", *[word for key, value in {"way": given.what, "shares": json.dumps(shares), "tries": given.tries, "beside": given.beside, "furb": given.furb, "bound": given.bound / len(shares)}.items() for word in ("-f", f"{key}={value}")], check=True); time.sleep(6)
  print(sh("gh", "run", "list", "-R", "uael/furb-bench", "-w", "board.yml", "-L", "9", "--json", "databaseId,displayTitle", "--jq", f'[.[] | select(.displayTitle == "{given.what}")][0].databaseId').stdout.strip())


if __name__ == "__main__": main()
