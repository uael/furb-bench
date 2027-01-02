#!/usr/bin/env python3
"""furb on the tasks of the Harness Leaderboard, whose runs of 28 other harnesses are public: https://huggingface.co/spaces/harness-hub/harness-leaderboard

  board.py go <way> [task,..|first|rest] [--machines 8] [--tries 1] [--beside 2] [--furb v0.5.2290] [--bound 0]   deals the tasks to machines of GitHub, and prints the run
  board.py take <run>                                                                                brings what a run of GitHub gave into board/<run>
  board.py table <run,..>                                                                            judges these runs of furb and of Pi by the plan below, and the first 20 tasks of furb alone by what ends the round there
  board.py play <way> <task,..> ..                                                                    what each machine does: it needs Docker, Harbor and x86

A way is `oracle`, the known solution by Harbor itself, `nop`, which does nothing, `furb`, `pi`, or `known-furb` and `known-pi`: the harness itself, whose model is this file and lays the known solution, at no cost.
A real model is asked only with a --bound above 0, the dollars of all machines together, and the key OPENROUTER_API_KEY in the secrets of the repository. The meter alone holds it: a box knows the address of the meter and nothing else.

What is the same as on the board: the tasks, their commits, their boxes with processors, memory and time, the model with its host, its effort, its window and its longest reply, and the price of a token. A new trial takes the place of one that the machine or the network ended, and of no other.
What is not: the machines, so no seconds are compared but between furb and Pi here, which is in the version of the board.
All 195 tasks count. On 29 December 2026 the known solution passed 192 of them in these boxes. Those of build-cython-ext, mcmc-sampling-stan and protein-assembly fetch what has changed since, but their judges still run, and agents of the board solved each. Where nothing was done, the judge passed none of the 195.

The plan, as it was written down before the first run with a real model:
- furb and Pi play the same 163 tasks here once each, in the same hours: those at which the board has Pi on our host of the model, deepinfra. By the prices of 1 January that is some 17 dollars, and the bound is 25. Until 1 January 2027 the plan took Pi from the board and played it here as a control alone. Then, before any task of the round, Pi played the 20 practised tasks here: it solved 39 of 40 tries against 38 of 54 there, 27.5 points more [10.3 44.7], and wrote 1.20 times as much [0.96 1.49]. So the public tries do not hold here, and beside them furb would have looked better than it is.
- Ten tasks come before it, by furb alone, to see that it works here with a real model. They stand in no table. What they teach may still change furb, and from the round on it is one release, v0.5.2290, the build of commit 943dc4592 of 1 January 2027, which holds the repairs of what the ten and the practice showed. Until 18:20 of that day the plan named 0.6.0, which was not out.
- Behind these ten, on 1 January 2027 from 14:00 on, furb practises on 20 of the 163, those of PRACTISED, and once more on gcode-to-text of the ten. They are the first 20 by the sha256 of their names, and none of the 20 with which the round begins. What they teach is repaired where it hurts any work, and nothing is changed for one task. They count in the round as all others, and its result is told with them and without them.
- What is on in furb: of the kits of its release those for what Pi has in itself, which are providers, rules, images and compact, and no other, so this is not quite the furb of a first start. Nothing of a person is there. furb shortens its past at 629,000 tokens, and the longest of the ten tasks had 160,000. on.txt of each trial shows all of it.
- The round begins with 20 of the 163, drawn by chance, which count in it as all others. It ends there when the interval of the dollars of furb over those of Pi lies above 1 already, or when at their price the whole would pass the bound. Then that is told as its result.
- The bound of 25 is that of four runs together: 2.4 for the first 20 of each harness, for which the board says 0.63 for Pi, and 10.1 for the rest of each, for which it is some 7.8. A machine gets its share of it, so a run has room for one that draws the dear tasks. Since 2 January 2027, before the round, a try begins only while 0.20 is left for it and for each beside it, so the bound ends none in its middle: one that did not begin is played by a run more, for both harnesses alike.
- First question: does furb cost less? Its dollars over those of Pi, both here, by the mean over the tasks of what the logs differ. It HOLDS when the 95 % interval lies below 1, is REFUTED when it lies above, and is NOT SHOWN else.
- Second question: does furb solve no fewer? It is REFUTED when the interval of what furb solves more than Pi, in points of 100, lies below 0, HOLDS when it lies above -8, and is NOT SHOWN else.
- A try that the clock of its task cut has the dollars of a part of the work, and furb and Pi are not cut at the same place. So a second row, which decides nothing, leaves out each task where the clock cut a try of either side.
- Where one is NOT SHOWN, a second try of both makes it sharper: that is said with its price, and not played in silence.
- Only the harness asks the model. In the practice a script that the model wrote found the address of the meter and asked there for the answer of its task, and got none that helped. So the meter refuses each request without the instructions and the tools with which the harness of that trial began, for both alike, and `strays` counts them in its row.
- A reply that its harness left before its end counted for nothing in the ten and the practice, so their dollars are too low where furb cut one. Since 2 January 2027, before the round, the meter then stops the host too and takes what OpenRouter bills for the part that came.
- It says nothing of minutes, of other models or of long work.
"""
import argparse, base64, collections, concurrent.futures, contextlib, csv, datetime, gzip, http.client, http.server, io, json, math, os, pathlib, random, re, shutil, socket, statistics, subprocess, sys, tarfile, threading, time, urllib.error, urllib.request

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
ROUTER = "https://openrouter.ai/api/v1"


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
  protocol_version, way, bound, spent, count, own = "HTTP/1.1", "", 0, 0, collections.Counter(), {}
  class Spent(RuntimeError): pass
  free, runs, room = 0.2, 0, threading.Condition()  # the dollars that are left for a try when it begins. The dearest of 123 took 0.14
  @classmethod
  @contextlib.contextmanager
  def share(cls):
    """Lets a run begin once its `free` dollars are left for it and for each one beside it, so the bound ends none that stays below that."""
    fits = lambda: cls.way.startswith("known") or cls.spent + cls.free * (cls.runs + 1) <= cls.bound
    with cls.room:
      cls.room.wait_for(lambda: fits() or not cls.runs)
      if not fits(): raise cls.Spent(f"no run begins: {cls.spent:.2f} of the {cls.bound:.2f} dollars of this machine are spent, and a run needs {cls.free:.2f} free")
      cls.runs += 1
    try: yield
    finally:
      with cls.room: cls.runs -= 1; cls.room.notify_all()
  later, last = (1, 2, 4, 8, 15, 30), {}  # the seconds between the asks what a reply cost, and the input of the last reply of each trial
  def log_message(self, *_): pass

  def says(self, status, value):
    data = json.dumps(value).encode(); self.send_response(status); self.send_header("Content-Type", "application/json"); self.send_header("Content-Length", str(len(data))); self.end_headers(); self.wfile.write(data)

  def do_GET(self):
    if not self.path.endswith("/v1/models"): return self.says(404, {"error": {"message": "only /models and /chat/completions are here"}})
    self.says(200, {"data": [{"id": MODEL, "name": MODEL, "context_length": WINDOW, "top_provider": {"context_length": WINDOW, "max_completion_tokens": LONGEST}, "architecture": {"input_modalities": ["text", "image"]}, "supported_parameters": ["reasoning", "tools", "tool_choice"],
      "pricing": dict(zip(("prompt", "input_cache_read", "completion"), (f"{one / 1e6:.10f}" for one in PRICE)))}]})

  def left(self):
    """Whether the harness closed its end. A write alone can tell it late, since what stands between still takes the bytes."""
    try: return not self.connection.recv(1, socket.MSG_PEEK | socket.MSG_DONTWAIT)
    except BlockingIOError: return False

  def streams(self, chunks):
    """Whether the harness heard all. Once it has left nothing more is read, so the host stops too."""
    self.close_connection = True
    try: self.send_response(200); self.send_header("Content-Type", "text/event-stream"); self.send_header("Connection", "close"); self.end_headers()
    except OSError: return False
    for chunk in chunks:  # a fault of this line is one of the host
      try:
        if self.left(): return False
        self.wfile.write(chunk); self.wfile.flush()
      except OSError: return False
    return True

  def settles(self, row, body, pieces):
    """What a reply cost that did not come to its end, as OpenRouter bills it. Where it does not say so, the count is reckoned: what the trial asked before comes from the cache, and each piece is a token."""
    for wait in Meter.later if row.get("id") else ():
      time.sleep(wait)
      try:
        with urllib.request.urlopen(urllib.request.Request(f"{ROUTER}/generation?id={row['id']}", headers={"Authorization": f"Bearer {Meter.key}"}), timeout=30) as answer: said = json.load(answer)["data"]
      except (OSError, ValueError, KeyError): continue  # it knows a reply only some seconds later
      if said.get("total_cost") is not None and said.get("native_tokens_prompt"): return row.update(input=said["native_tokens_prompt"], cached=said.get("native_tokens_cached") or 0, output=said.get("native_tokens_completion") or 0, thought=said.get("native_tokens_reasoning") or 0, billed=said["total_cost"])
    whole = len(json.dumps(body["messages"])) // 4; row.update(input=whole, cached=min(whole, Meter.last.get(row["trial"], 0)), output=pieces, reckoned=True)

  def do_POST(self):
    trial, body = self.path.split("/")[1], json.loads(self.rfile.read(int(self.headers["Content-Length"])))
    if not self.path.endswith("/v1/chat/completions"): return self.says(404, {"error": {"message": "only /models and /chat/completions are here"}})
    tools, first = [one["function"]["name"] for one in body.get("tools") or ()], (body.get("messages") or [{}])[0]; own = json.dumps([tools, first])
    with LOCK:
      if stray := first.get("role") not in ("system", "developer") or not tools and "furb" not in Meter.way or self.own.setdefault(trial, own) != own: pass  # a script in the box found this address: the harness brings its own instructions and tools with each request, and furb has no tool
      else: asked = self.count[trial]; self.count[trial] += 1
    if stray: note("calls.jsonl", {"trial": trial, "t": time.time(), "status": 403, "stray": json.dumps(body)[-2000:]}); return self.says(403, {"error": {"message": "only the harness of this trial asks here"}})
    if Meter.way.startswith("known"):
      calls = known(Meter.way.removeprefix("known-"), trial.rsplit(".", 2)[0], asked)[:1]  # a task can have a dot in its name
      delta = {"role": "assistant", "content": None, "tool_calls": [{"index": 0, "id": f"call_{asked}", "type": "function", "function": {"name": name, "arguments": json.dumps(given)}} for name, given in calls]} if calls and tools else {"role": "assistant", "content": calls[0][1]["program"] if calls else "It is done."}
      note("calls.jsonl", {"trial": trial, "t": time.time(), "said": calls[0][0] if calls else "the end", "asked": {key: value for key, value in body.items() if key not in ("messages", "tools")}, "letters": len(json.dumps(body["messages"]))})
      base = {"id": f"known-{asked}", "object": "chat.completion.chunk", "created": int(time.time()), "model": MODEL}
      return self.streams([b"data: " + json.dumps({**base, "choices": [{"index": 0, "delta": delta, "finish_reason": None}]}).encode() + b"\n\n",
        b"data: " + json.dumps({**base, "choices": [{"index": 0, "delta": {}, "finish_reason": "tool_calls" if calls and tools else "stop"}], "usage": {"prompt_tokens": 1, "completion_tokens": 1, "total_tokens": 2}}).encode() + b"\n\n", b"data: [DONE]\n\n"])
    if Meter.spent >= Meter.bound: return self.says(402, {"error": {"message": f"the bound of this machine, {Meter.bound} dollars, is reached"}})
    body.update(model=MODEL, provider={"order": [HOST], "allow_fallbacks": False}, reasoning={"effort": EFFORT}, usage={"include": True}); body.pop("reasoning_effort", 0); body.pop("stream_options", 0)
    row, pieces = {"trial": trial, "t": time.time(), "status": 0}, collections.Counter()
    try:
      with urllib.request.urlopen(urllib.request.Request(ROUTER + "/chat/completions", json.dumps(body).encode(), {"Content-Type": "application/json", "Authorization": "Bearer " + Meter.key}), timeout=900) as answer:
        row["status"] = answer.status
        def heard():
          for line in answer:
            row.setdefault("first", round(time.time() - row["t"], 3))
            if line.startswith(b"data: {"):
              said = json.loads(line[6:]); used = said.get("usage"); row["host"] = said.get("provider") or row.get("host"); row["id"] = said.get("id") or row.get("id"); pieces["n"] += bool(said.get("choices"))
              row["why"] = next((one["finish_reason"] for one in said.get("choices") or [] if one.get("finish_reason")), row.get("why"))
              if used: row.update(input=used["prompt_tokens"], cached=(used.get("prompt_tokens_details") or {}).get("cached_tokens") or 0, output=used["completion_tokens"], thought=(used.get("completion_tokens_details") or {}).get("reasoning_tokens") or 0, billed=used.get("cost"))
              if said.get("error"): row["error"] = said["error"]
            yield line
        if not self.streams(heard()) and not row.get("why"): row["cut"] = True
    except urllib.error.HTTPError as no: row["status"] = no.code; data = no.read(); row["error"] = data.decode(errors="replace")[:500]; self.says(no.code, {"error": {"message": row["error"], "code": no.code}})
    except (OSError, http.client.HTTPException) as no:  # the host let its reply go
      row["error"] = repr(no)
      if not row["status"]: self.says(502, {"error": {"message": row["error"]}})
    finally:
      row["took"] = round(time.time() - row["t"], 3)
      if row["status"] == 200 and "input" not in row: self.settles(row, body, pieces["n"])
      Meter.last[trial] = row.get("input") or Meter.last.get(trial, 0); row["usd"] = dollars(row.get("input", 0), row.get("cached", 0), row.get("output", 0))
      with LOCK: Meter.spent += row.get("billed") or row["usd"]
      note("calls.jsonl", row)


def paid(bound):
  """The key, once OpenRouter says for nothing that it takes it and that this much is left on it: else no box is built."""
  key = os.environ.get("OPENROUTER_API_KEY", "").strip()  # a line end that came along with it is no header
  if not key: sys.exit("no OPENROUTER_API_KEY in the secrets of uael/furb-bench. Its person sets one: gh secret set OPENROUTER_API_KEY -R uael/furb-bench")
  try: left = json.load(urllib.request.urlopen(urllib.request.Request(ROUTER + "/key", headers={"Authorization": "Bearer " + key}), timeout=60))["data"]["limit_remaining"]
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
    """One try, with its row. One that the money of this machine no longer covers does not begin, and its row says so."""
    try:
      with Meter.share(): return tries_(name, n)
    except Meter.Spent as why: row = {"task": name, "set": all_[name].parent.parent.name, "way": way, "try": n, "reward": None, "calls": 0, "no": "not begun", "why": str(why), "input": 0, "cached": 0, "output": 0, "usd": 0, "billed": 0}; note("rows.jsonl", row); print(json.dumps(row), flush=True); return row

  def tries_(name, n):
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
    row.update(calls=sum("stray" not in call for call in mine), strays=sum("stray" in call for call in mine), **{key: sum(call.get(key) or 0 for call in mine) for key in ("input", "cached", "output", "usd", "billed")})
    image = re.search(r'^docker_image = "(.+)"', (all_[name] / "task.toml").read_text(), re.M)
    if n == tries: sh("docker", "image", "rm", "-f", image[1]); sh("docker", "image", "prune", "-f"); sh("docker", "builder", "prune", "-f")
    note("rows.jsonl", row); print(json.dumps(row), f"{shutil.disk_usage('/').free >> 30} GB free", flush=True)
    return row

  with concurrent.futures.ThreadPoolExecutor(beside) as pool: rows = list(pool.map(lambda name: [one(name, n) for n in range(1, tries + 1)], names))
  print(f"{sum(row['reward'] == 1 for some in rows for row in some)} of {sum(map(len, rows))} solved")
  if lacks := sorted({row["task"] for some in rows for row in some if row.get("no") == "not begun"}): print("not begun for want of money, so play them by `go` again:", ",".join(lacks))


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
  """What Pi did on our host of the board, at the tasks that furb and Pi play here, and those with which both begin."""
  there = public(HOST.partition("/")[0])["pi"]
  return there, sorted(random.Random(20).sample(sorted(there), 20))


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


def begun(own, there, first, bound=25):
  """Whether the round goes on behind its first tasks."""
  if len(own["furb"].keys() & own["pi"].keys() & {*first}) < 2: sys.exit("these runs hold no two of the first tasks with a verdict of furb and of pi. `board.py go furb first` and `board.py go pi first` play them")
  ratio, price = against(own["furb"], own["pi"])[1], lambda rows, n: sum(statistics.mean(row[n] for row in tries) for tries in rows.values())
  whole = sum(price(rows, 2) / price({task: there[task] for task in rows}, 1) for rows in own.values()) * price(there, 1)  # what is billed here for a dollar of Pi on the board, over all tasks
  print(f"furb costs {ratio[0]:.2f} [{ratio[1]:.2f} {ratio[2]:.2f}] of the dollars of Pi, and the whole would be billed ${whole:.2f}. The first tasks lack: {' '.join(f'{way}/{task}' for way in ('furb', 'pi') for task in first if task not in own[way]) or 'nothing'}")
  print("the round", "ENDS here" if ratio[1] > 1 or whole > bound else "goes on")


def table(runs):
  """The plan of the head, judged on these runs, and beside it where the board has the others."""
  own, all_, (there, first) = ours(runs), public(), planned()
  if not (own["furb"].keys() | own["pi"].keys()) - {*first}: return begun(own, there, first)
  if missing := [way for way in ("furb", "pi") if len(own[way]) < 2]: sys.exit(f"these runs hold no two tasks with a verdict of {' and of '.join(missing)}. `board.py take <run>` brings one")
  furb, pi = own["furb"], own["pi"]
  def told(what, one, two):
    points, dollars, count, paid = against(one, two)
    print(f"{what}: {points[0]:+.1f} points [{points[1]:+.1f} {points[2]:+.1f}] on {count} tasks, dollars {dollars[0]:.2f} [{dollars[1]:.2f} {dollars[2]:.2f}] on {paid}")
    return points, dollars
  for way in "furb", "pi":
    tries = [row for rows in own[way].values() for row in rows]
    print(f"{way}: {sum(row[0] for row in tries)} of {len(tries)} solved for ${sum(row[1] for row in tries):.2f}. The plan lacks: {' '.join(sorted(there.keys() - own[way].keys())) or 'nothing'}")
  points, dollars = told("furb beside Pi, both here", furb, pi)
  told("the same without the tasks on which furb practised", {task: tries for task, tries in furb.items() if task not in PRACTISED}, pi)
  told("the same without the tasks where the clock cut a try of either", {task: tries for task, tries in furb.items() if not any(row[-1] for row in tries + pi.get(task, []))}, pi)
  print(f"furb costs less: {'HOLDS' if dollars[2] < 1 else 'is REFUTED' if dollars[1] > 1 else 'is NOT SHOWN'}")
  print(f"furb solves no fewer: {'is REFUTED' if points[2] < 0 else 'HOLDS' if points[1] > -8 else 'is NOT SHOWN'}")
  told("Pi here beside Pi on the board, both on our host: how far the board holds here", pi, there)
  for name, tasks in sorted(all_.items()): name != "pi" and told(f"  {name} beside Pi, both on the board", tasks, all_["pi"])


def when(text): return datetime.datetime.fromisoformat(text).timestamp()


def main():
  parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
  parser.add_argument("do", choices=("go", "take", "table", "play")); parser.add_argument("what"); parser.add_argument("names", nargs="?", default="")
  for name, kind, value in ("machines", int, 8), ("tries", int, 1), ("beside", int, 2), ("furb", str, "v0.5.2290"), ("bound", float, 0): parser.add_argument("--" + name, type=kind, default=value)
  given = parser.parse_args(); names = given.names.split(",") if given.names else []
  if given.do == "take": return print(sh("gh", "run", "download", given.what, "-R", "uael/furb-bench", "-D", STORE / given.what, check=True).stdout, STORE / given.what)
  if given.do == "table": return table(given.what.split(","))
  if given.do == "play": return play(given.what, names, given.tries, given.beside, given.bound)
  compile((TOP / "boxes.py").read_text(), "boxes.py", "exec")  # a slip there ends each box within seconds, and costs all machines
  all_ = tasks()
  if names in (["first"], ["rest"]): there, first = planned(); names = first if names == ["first"] else sorted({*there} - {*first})
  if wrong := set(names) - set(all_): sys.exit(f"no tasks of the board: {', '.join(sorted(wrong))}")
  if given.what in ("furb", "pi") and not given.bound: sys.exit("a real model needs --bound, the dollars that all machines together may take")
  if sh("gh", "release", "view", given.furb, "-R", "uael/furb").returncode: sys.exit(f"uael/furb has no release {given.furb}: name one by --furb")
  most = clock()
  order = sorted(names or (planned()[0] if given.what in ("furb", "pi") else all_), key=lambda name: (all_[name].parent.parent.name, -most[name], name)); shares = [",".join(order[n::given.machines]) for n in range(min(given.machines, len(order)))]
  sh("gh", "workflow", "run", "board.yml", "-R", "uael/furb-bench", *[word for key, value in {"way": given.what, "shares": json.dumps(shares), "tries": given.tries, "beside": given.beside, "furb": given.furb, "bound": given.bound / len(shares)}.items() for word in ("-f", f"{key}={value}")], check=True); time.sleep(6)
  print(sh("gh", "run", "list", "-R", "uael/furb-bench", "-w", "board.yml", "-L", "9", "--json", "databaseId,displayTitle", "--jq", f'[.[] | select(.displayTitle == "{given.what}")][0].databaseId').stdout.strip())


if __name__ == "__main__": main()
