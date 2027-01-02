#!/usr/bin/env -S uv run -q --no-project --python 3.14 --with duckdb --with pyarrow --with jinja2 python -B
"""Does an agent of furb do tasks that it never saw for less money, with the functions that earlier agents wrote and kept in the same repository?

  kept.py prove [want]                              tries each candidate of kept_tasks.json with no model, the newest first, until so many of each repository hold: its known solution passes and its untouched start fails
  kept.py take                                      writes the ten repositories with their tasks into kept.json, from what was proved
  kept.py practice|sealed [repository,..]           plays what is missing of it here: it needs Docker, x86 and the folder of a release of furb
      --known        in place of a model this file lays the known solution, at no cost
      --bound 0      the dollars that this machine may take in all, with the key in OPENROUTER_API_KEY
      --first 6,4    so many practice and sealed tasks of each repository
      --beside 2     so many runs at once
  kept.py gather RUN,..                             lays what runs of kept.yml at GitHub played beside what lies here
  kept.py table [over]                              judges what was played by the plan below. `over` says that money ended the sealed runs before their fourth round

The plan, as it was written down before the first run that counts:
- The tasks are of SWE-rebench V2.1: ten repositories with ten tasks each, by their dates. The six older ones are practice, the four later ones are sealed. Each is a fresh session at the commit of its task, and the judge is that of the makers. A task gets the words of its issue and, where its makers wrote one down, the interface that the hidden tests call.
- Practice goes one task after the other. Each session has the functions that were kept so far. When its turn has ended it gets one message, KEEP below, and what it defines there is kept for the next ones. A function that two practice sessions in a row had and did not use leaves, and so does one that furb does not load. An older one keeps its text until a session defines it anew behind the message. A session that its clock cut gets no message. Two repositories played their first task before the round, each with its twin, by a message that did not say what a function may name, and one lost all four of its functions for a folder that only its session held. Those four runs count nowhere, and both pairs are played anew.
- Each sealed task is played five times, in turned order, on one release, one model and one effort: twice with the functions of its own repository, twice with none, and once with those of the next repository in the list, which shows what any functions do.
- The first question is the cost. For each sealed task the log of the dollars with its own functions over those with none, each as the mean of its two runs. Of the four tasks of a repository that is one mean, and the 95 % range is that of the ten means, since the functions were drawn once for each repository.
- It HOLDS when this range lies below 1, its own functions are also cheaper over the tasks that all four runs of both solved, so that giving up early is no gain, and they solve no more than 5 of the 40 tasks fewer than none. It is REFUTED when the range lies above 1. Else it is NOT SHOWN. Beside it stands the range of the points in solved tasks.
- The foreign functions decide what may be said and not whether it holds: when own beats none and not foreign, then functions of earlier agents help, and nobody says that those of this repository do.
- What the practice cost is told beside it, and after how many tasks it has paid for itself.
- The first practice task of each repository is played once more, with nothing kept. It shows how far two equal runs lie apart. When the standard deviation of one run is above 0.20 in the log of its dollars, two more sealed tasks of each repository are played where it has them, and that is settled before the first sealed run.
- A run that the machine, the network or the account ended is played again, for each way alike. One that met its clock, refused or ended by a fault of its session counts as it ended. A judge that failed judges the same patch again. All runs are of one release, one model and one effort, or the table says nothing. No task is taken out once an agent has played it. We look twice: after the practice, and at the end. If fewer than 15 or more than 52 of the 60 practice tasks are solved, other tasks are taken before any sealed one was played.
- Changed on 2 January 2027, after the practice had begun and before the first sealed run: once furb cuts a reply, the meter closes its own connection too, so the host stops, and the cost of the part that came is asked of OpenRouter. Before, the meter read such a reply to its end, so the host wrote on for minutes for nobody and all of it was billed. What an agent reads and does is the same. The practice that had begun keeps the dollars of the older meter, so they are too high where a reply was cut, and so may be the spread of two equal runs. `cuts` of a row counts such replies by the new meter alone. By that waste getmoto/moto reached the bound of its machine in its fourth task: it goes on from there, and its broken run counts as spent and in no result.
- Changed on 2 January 2027, after 59 of the 60 practice tasks and before the first sealed run, so none of it knows how the ways compare:
  - Four sealed tasks of each repository are played and not six. Two equal runs lie 0.48 apart in the log of their dollars, above the 0.20 at which this plan adds two. We take four for money alone: six would go past what was given for this round. Four is final: no task is added once a sealed run was seen, also when the result is NOT SHOWN.
  - The tasks stay, though the rule above for other ones was met: 54 of the 59 were solved, and its end was 52. The first question is the cost, for which solved runs are good, and other tasks would need a practice of their own. The price of it: where nearly all is solved with no function, the round can show that functions lose tasks and hardly that they win some.
  - The dollars that are judged are `usd`, the tokens at the list price of the model. `billed` is what OpenRouter took. All replies came from one host, and yet it took from 0.6 to 1.7 times the list price for nine of ten replies, which no function changes, so it only says what the round cost.
  - The bound of a machine ends no run any more. It had ended two in their middle, moto-8316 and pyccel-2200, which were played anew, and that takes out dear runs. Now a run begins only while a whole dollar is free for it and for each one beside it, more than any run of the practice took. What the bound still ends, since runs took more than that, stands beside the result.
  - The sealed runs go in rounds, and a round is the next task of all ten repositories, the older first: `--first 6,1`, then `6,2` with the runs before it as `from`. Between two rounds we look at the credit alone. Only money stops them: a round begins when what is left of the dollars that were given covers what 95 of 100 rounds take, each drawn from the practice runs of its repositories. The person who pays may also set three rounds as the most, before the first one.
  - Only whole rounds are judged, and a run of a round that stayed in part counts as spent and in no result. Nobody sees how the ways compare before the last round: `table` tells it after four, or by `table over` once money ended them. With three or four rounds the rule above speaks, and own functions may then solve an eighth of the tasks fewer, which is 5 of 40 and 3 of 30. With one or two it says neither that it holds nor that it is refuted, and the numbers stand there alone.
  - Two practice runs were ended by a fault of keeps() here and not by a machine: pyccel-2158, whose agent defined a plain function with an await in it, and cfn-lint-3593, where a function called one that the session had deleted again. Both were played anew, so the functions of these two repositories come from the second session. The first ones took 0.36 and 0.12 dollars and count in no result. Such a function now leaves with its reason. No sealed run calls keeps().
- It says nothing of other models, of minutes, or of repositories that differ from these ten.

The box of a run is the image of its task with no network at all, as its judge has it. A second container in the same network of one machine carries what it asks there to the meter of board.py, and nowhere else."""
import argparse, ast, builtins, collections, concurrent.futures, contextlib, json, math, os, pathlib, shlex, shutil, socketserver, sqlite3, statistics, subprocess, sys, symtable, tempfile, threading, time
import board, tokens

TOP = pathlib.Path(__file__).resolve().parent
STORE = pathlib.Path(os.environ.get("KEPT_STORE", TOP / "kept"))
FURB = pathlib.Path(os.environ.get("KEPT_FURB") or os.path.dirname(os.path.realpath(shutil.which("furb") or "furb")))  # the folder of a release for Linux
MAKERS, AT = ("https://github.com/SWE-rebench/SWE-rebench-V2.git", "5792b7851d20bb30b60bf5841834cacd6ce07582"), "hf://datasets/ibragim-bad/SWE-rebench-V2.1@26c0145ded93168b0d5d095420155901ad2d5a2f/**/*.parquet"  # each at one commit, so that all machines have the same tasks and the same judge
PRACTICE, SEALED, TURN, ASKED, FREE = 6, 4, 3000, 900, 1.0  # the seconds of a task are those of its makers, then those of the message, and the dollars that are free for a run when it begins
WAYS = ("own", "none", "foreign", "own", "none")
ON = ("providers", "rules", "images", "compact")  # the kits of furb that the board has on, too
PORT = 8099
KEEP = """The next tasks in this repository go to fresh agents, who know nothing of this one. Define, in one program, the functions that would have saved you work here and will save them the same, such as one that runs the tests of a single file the way this repository wants it, or one that shows where a thing of its kind is registered. Each works from the root of any checkout of this repository and has one line of docstring that says when to call it. It names only your verbs, modules that it imports itself, plain values and the other functions of this program: all else of this session, such as a folder that you noted, is gone for the next agent. Call each once, so that you see it work. Define none for what only this task needed, or for what a verb of yours does already. When nothing is worth keeping, define nothing."""
CARRY = f"""import socket, threading
def carry(a, b):
  try:
    while got := a.recv(65536): b.sendall(got)
  except OSError: pass
  try: b.shutdown(socket.SHUT_WR)
  except OSError: pass
door = socket.create_server(("127.0.0.1", {PORT}))
while True:
  one = door.accept()[0]; to = socket.socket(socket.AF_UNIX); to.connect("/door/meter")
  for pair in (one, to), (to, one): threading.Thread(target=carry, args=pair, daemon=True).start()
"""
LOCK = threading.Lock()


def lines(path): return [json.loads(line) for line in open(path)] if path.exists() else []
def note(path, row):
  with LOCK, open(path, "a") as file: file.write(json.dumps(row) + "\n")
def docker(*words, **more):
  got = subprocess.run(["docker", *map(str, words)], capture_output=True, **{"text": True, **more})
  if got.returncode: raise RuntimeError(f"docker {' '.join(map(str, words))[:200]}: {(got.stderr if isinstance(got.stderr, str) else got.stderr.decode(errors='replace'))[-400:]}")
  return got.stdout


# The tasks and their judge

def rows(ids):
  """What the makers say of these tasks, asked of them once."""
  at = STORE.parent / "kept-rows"; at.mkdir(parents=True, exist_ok=True)
  if lacks := [id for id in ids if not (at / f"{id}.json").exists()]:
    import duckdb
    db = duckdb.connect(); db.execute("INSTALL httpfs; LOAD httpfs;"); got = db.execute(f"SELECT * FROM '{AT}' WHERE list_contains(?, instance_id)", [lacks]); names = [one[0] for one in got.description]
    for row in (dict(zip(names, one)) for one in got.fetchall()):
      new = at / f"{row['instance_id']}.{threading.get_ident()}"; new.write_text(json.dumps(row, default=str)); new.replace(at / f"{row['instance_id']}.json")  # whole at once, since several runs of one task begin together
  return {id: json.loads((at / f"{id}.json").read_text()) for id in ids}


def judged(row, patch=None):
  """What the hidden tests say of a patch, or of the known solution. Their container has the processors, the memory and the closed network of a run, and ends. A judge that says nothing of any test is asked again, and a docker that does not begin it is a fault and no verdict."""
  with LOCK:
    if not (at := STORE.parent / "kept-judge").exists():
      shutil.rmtree(new := at.with_name("kept-judge-new"), ignore_errors=True); subprocess.run(["git", "init", "-q", new], check=True)
      for words in (["fetch", "-q", "--depth", "1", *MAKERS], ["checkout", "-q", "FETCH_HEAD"]): subprocess.run(["git", "-C", new, *words], check=True)
      new.rename(at)
    if str(at) not in sys.path: sys.path[:0] = [str(at), str(at / "scripts")]
    import eval as makers
    plain = subprocess.run
    class bounded:  # in place of the module subprocess in their file alone
      @staticmethod
      def run(words, **more): return plain([*words[:3], "--network", "none", "--cpus", "4", "--memory", "6g", *words[3:-1], f"timeout -k 9 2400 bash -c {shlex.quote(words[-1])}"] if words[:3] == ["docker", "run", "--rm"] else words, **more)
    makers.subprocess = bounded
  for _ in range(3):
    began = time.time(); got = makers.evaluate_harbor_instance(row, row["image_name"], None if patch is None else {"patch": patch})
    if got["exit_code"] == 124 or got["exit_code"] != 125 and (got["fail_to_pass"] or got["pass_to_pass"]): break
  if got["exit_code"] == 125: raise RuntimeError("docker did not begin the judge, three times")
  of = lambda part: f"{sum(map(bool, part.values()))}/{len(part)}"
  return {"ok": bool(got["passed_match"]), "hidden": of(got["fail_to_pass"]), "hold": of(got["pass_to_pass"]), "code": got["exit_code"], "s": round(time.time() - began)}


def prove(want):
  tasks, out = json.loads((TOP / "kept_tasks.json").read_text()), TOP / "kept_tries.jsonl"; done = {row["id"]: row for row in lines(out)}
  facts = rows([one["id"] for some in tasks.values() for one in some if one["id"] not in done])
  def repository(name):
    held, last = sum(done[one["id"]]["holds"] for one in tasks[name] if one["id"] in done), None
    for one in reversed(tasks[name]):
      if held >= want: break
      if one["id"] in done: continue
      if shutil.disk_usage("/").free < 25e9: print(name, "stops: less than 25 GB are free", flush=True); break
      line = {"id": one["id"], "repo": name, "made": one["made"], "holds": False}
      try:
        row, began = facts[one["id"]], time.time(); docker("pull", "-q", row["image_name"]); line["pull_s"] = round(time.time() - began)
        if last: subprocess.run(["docker", "rmi", "-f", last], capture_output=True)
        last = row["image_name"]; line["solved"] = judged(row); line["start"] = judged(row, ""); line["holds"] = line["solved"]["ok"] and not line["start"]["ok"]; held += line["holds"]
      except Exception as fault:
        line["error"] = repr(fault)[:400]
        if "toomanyrequests" in line["error"]: print(name, "stops:", line["error"], flush=True); break
      note(out, line); print(json.dumps(line), flush=True)
    if last: subprocess.run(["docker", "rmi", "-f", last], capture_output=True)
  with concurrent.futures.ThreadPoolExecutor(2) as pool: list(pool.map(repository, tasks))


def take():
  """The ten repositories with the most candidates of which ten hold, at most seven of one language, each with its twelve newest that hold, or as many as it has from ten on, in the order of their dates: six of practice, four sealed ones, and up to two that nobody plays since the plan took four."""
  tasks, held, taken, spoken = json.loads((TOP / "kept_tasks.json").read_text()), collections.defaultdict(list), {}, collections.Counter()
  for row in sorted(lines(TOP / "kept_tries.jsonl"), key=lambda row: row["made"]): held[row["repo"]] += [row["id"]] * row["holds"]
  for name in sorted(tasks, key=lambda name: (-len(tasks[name]), name)):
    if len(held[name]) < PRACTICE + SEALED or len(taken) == 10: continue
    language = rows(held[name][-1:])[held[name][-1]]["language"]
    if spoken[language] < 7: spoken[language] += 1; taken[name] = held[name][-PRACTICE - SEALED - 2:]
  (TOP / "kept.json").write_text(json.dumps(taken, indent=1) + "\n"); print(len(taken), "repositories:", ", ".join(taken), dict(spoken))


# What a session leaves to the next ones

def tree(text):
  """What is whole of a program: one that was cut still ran up to its cut."""
  some = text.split("\n")
  while some:
    try: return ast.parse("\n".join(some))
    except SyntaxError as fault: some = some[:min(len(some), fault.lineno or 1) - 1]
  return ast.parse("")


def programs(log, since=0, until=math.inf):
  """The programs of the model in a log of furb, by when each began."""
  text, began = collections.defaultdict(str), {}
  with sqlite3.connect(log) as db:
    for at, said in db.execute("select at, said from log where kind = 'wrote' order by row"): words = tokens.whole(db, said); began.setdefault(words[1], at); text[words[1]] += words[2] or ""
  return [tree(text[id]) for id, at in began.items() if id.startswith("reply") and since <= at < until]


FUNCTIONS = ast.FunctionDef, ast.AsyncFunctionDef
def functions(program): return {node.name: node for node in program.body if isinstance(node, FUNCTIONS)}
def binds(node):
  """The names that a statement binds where it stands, and not those inside of a function, a class or a comprehension."""
  if isinstance(node, ast.alias): return {(node.asname or node.name).split(".")[0]}
  if isinstance(node, (ast.Lambda, ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp)): return set()
  if isinstance(node, (*FUNCTIONS, ast.ClassDef)): return {node.name}
  own = {node.id} if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Store) else {node.name} if isinstance(node, ast.ExceptHandler) and node.name else set()
  return own.union(*map(binds, ast.iter_child_nodes(node)))
def bound(programs):
  """What each name at the top of these programs holds at their end: its function, its import or its plain value, and None for what only the session held."""
  found = {}
  for node in (node for one in programs for node in one.body):
    if isinstance(node, ast.Delete):
      for one in node.targets: found.pop(getattr(one, "id", None), None)
      continue
    whole = isinstance(node, (*FUNCTIONS, ast.Import, ast.ImportFrom))
    if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
      try: ast.literal_eval(node.value); whole = True
      except ValueError: pass
    found |= dict.fromkeys(binds(node), node if whole else None)
  return found
def outside(node):
  """The names that a function takes from outside of itself, those of its defaults and decorators too."""
  def of(table): return {one.get_name() for one in table.get_symbols() if one.is_global() and one.is_referenced()} | {name for child in table.get_children() for name in of(child)}
  top = symtable.symtable(ast.unparse(node), "", "exec"); return {one.get_name() for one in top.get_symbols() if one.is_referenced()} | {name for table in top.get_children() for name in of(table)}


def keeps(log, asked, before, after, verbs, loads):
  """Makes the kit in the folder `after` of the one in `before` and of what the model defined behind the message. An older function keeps its text and its values, whatever this session bound to their names. A new one brings what of its session it names, and does not stay where that is no plain value, or where it would change a name of an older one. `loads` says whether furb takes a folder, and what it does not take leaves too. Says what was kept, what left and why."""
  old = ast.parse((before / "own/agent.py").read_text()) if (before / "own").exists() else ast.parse(""); had = functions(old); held = {name: node for name, node in bound([old]).items() if name not in had}; verbs = verbs - had.keys() - held.keys(); idle = json.loads((before / "idle.json").read_text()) if had else {}
  used = {node.id for one in programs(log, until=asked) for node in ast.walk(one) if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Load)} & had.keys()
  while more := {name for one in used for name in outside(had[one])} & had.keys() - used: used |= more
  idle = {name: 0 if name in used else idle[name] + 1 for name in had}; stay = {name: node for name, node in had.items() if idle[name] < 2}
  mine, new, fresh, left = bound(programs(log)), {}, {}, {name: "two sessions in a row did not use it" for name in had.keys() - stay.keys()}
  for one in programs(log, since=asked): new |= functions(one)
  kit, known = held | stay, verbs | {*dir(builtins)}; other = lambda one: one in kit and mine.get(one) and ast.unparse(kit[one]) != ast.unparse(mine[one])
  for name in new:
    found, todo, why = {}, [name], "furb has a verb of this name" if name in verbs else f"an older function has a value named {name}" if name in held else "" if isinstance(mine.get(name), FUNCTIONS) else "its name holds something else at the end"
    while todo and not why:
      one = todo.pop(); found[one] = mine.get(one) or had[one]
      try: needs = outside(found[one])
      except SyntaxError as fault: why = f"Python refuses {'it' if one == name else 'its ' + one}: {fault.msg}"; break  # ast takes a plain def with an await in it
      for need in sorted(needs - found.keys()):
        own = mine.get(need)
        if need in mine and not own: why = f"only that session held {need}"
        elif own and need in new or need not in known | kit.keys() and (own or need in had): todo.append(need)  # what the session deleted again has no own
        elif need in known and isinstance(own, (ast.Import, ast.ImportFrom)): todo.append(need)
        elif need in known and own: why = f"its {need} hides a name of furb"
        elif other(need): why = f"its {need} is not the {need} of an older function"
        elif need not in known | kit.keys(): why = f"only that session held {need}"
    if why: left[name] = why
    else: fresh |= found
  whole = kit | fresh; names = [name for name in whole if isinstance(whole[name], FUNCTIONS)]
  def lays(names):
    """Writes the kit of these functions, each behind what it needs."""
    out = {}
    def puts(one):
      if one not in out:
        out[one] = None
        for need in sorted(outside(whole[one]) & whole.keys()): puts(need)
        out[one] = out.pop(one) or whole[one]
    for one in names: puts(one)
    shutil.rmtree(after, ignore_errors=True); after.mkdir(parents=True)
    if out:
      for node in out.values():
        if isinstance(node, FUNCTIONS) and not ast.get_docstring(node): node.body.insert(0, ast.Expr(ast.Constant("An agent wrote it in an earlier task.")))
      (after / "own").mkdir(); (after / "own/kit.toml").write_text('title = "Own"\nabout = "Functions that agents wrote in earlier tasks"\nshown = true\n')
      (after / "own/agent.py").write_text('"""own: functions that agents wrote in earlier tasks."""\n' + "\n\n".join(map(ast.unparse, {id(node): node for node in out.values()}.values())) + "\n")
    return not out or loads(after / "own")
  if not lays(names):
    for name in names:
      if not lays([name]): left[name] = "furb does not load it"
    names = [name for name in names if left.get(name) != "furb does not load it"]
    if not lays(names): raise RuntimeError("the kept functions load one by one and not together")
  (after / "idle.json").write_text(json.dumps({name: 0 if name in fresh else idle[name] for name in names}))
  return {"kept": sorted(names), "new": sorted(new), "used": sorted(used), "left": {name: why for name, why in left.items() if name not in names or name in new}}


# A run

class Meter(board.Meter):
  """Does two things more than the meter of the board. It knows which trial still has a reply under way, since furb runs a program while its model writes it. And it notes what it refused since its bound or the credit was reached."""
  flying, runs, room = collections.Counter(), 0, threading.Condition()
  def do_POST(self):
    trial = self.path.split("/")[1]
    with LOCK: Meter.flying[trial] += 1
    try: super().do_POST()
    finally:
      with LOCK: Meter.flying[trial] -= 1
  def says(self, status, value):
    if status == 402: note(STORE / "calls.jsonl", {"trial": self.path.split("/")[1], "t": time.time(), "status": 402, "error": value["error"]["message"]})
    super().says(status, value)
  @classmethod
  @contextlib.contextmanager
  def share(cls):
    """Lets a run begin once a whole FREE is left for it and for each one beside it, so the bound ends none that stays below that."""
    fits = lambda: cls.way.startswith("known") or cls.spent + FREE * (cls.runs + 1) <= cls.bound
    with cls.room:
      cls.room.wait_for(lambda: fits() or not cls.runs)
      if not fits(): raise RuntimeError(f"no run begins: {cls.spent:.2f} of the {cls.bound:.2f} dollars of this machine are spent, and a run needs {FREE:.2f} free")
      cls.runs += 1
    try: yield
    finally:
      with cls.room: cls.runs -= 1; cls.room.notify_all()
  @classmethod
  def rests(cls, trial):
    until = time.time() + 600
    while cls.flying[trial] and time.time() < until: time.sleep(0.2)


class Door(socketserver.ThreadingMixIn, socketserver.UnixStreamServer): daemon_threads, request_queue_size = True, 64
KEEPING = set()
def known(_, id, asked):
  """What this file says in the place of a model: it lays the known solution, and asked what to keep after the first task of a repository it defines one function that later sessions call and one that they never do."""
  ends = "[answer('It is done', id) for id in [*asks]]\n"
  if id in KEEPING: KEEPING.discard(id); program = "" if all(id != some[0] for some in json.loads((TOP / "kept.json").read_text()).values()) else "async def first_lines(path):\n  'Call it to see how a file begins.'\n  return (await bash(f'head -n 3 {path}', ok=None)).strip()\ndef never_called():\n  'Nobody calls it.'\n  return 1\nprint(await first_lines('/etc/os-release'), never_called())\n"
  elif asked == 0: program = f"try: print('KEPT', await first_lines('/etc/os-release'))\nexcept NameError: print('NONE')\nprint(await bash('git apply -v -', stdin={rows([id])[id]['patch']!r}))\n"
  else: program = ""
  return [("python", {"program": program + ends})]


class Room:
  """The image of a task with furb in it and no network, where a session is asked. What it changed is the difference of two trees that git writes, whatever it committed."""
  def __init__(self, row, trial, own):
    self.row, self.trial, self.name, self.kept = row, trial, "kept-" + trial, STORE / "runs" / trial; shutil.rmtree(self.kept, ignore_errors=True); self.kept.mkdir(parents=True)
    self.ends(); docker("pull", "-q", row["image_name"])
    docker("run", "-d", "--init", "--name", self.name, "--network", "none", "--cpus", 4, "--memory", "6g", "-v", f"{FURB}:/opt/furb:ro", "-w", row["workdir"], *[word for one in row.get("env") or [] for word in ("-e", f"{one['name']}={one['value']}")], "--entrypoint", "sleep", row["image_name"], "infinity")
    docker("run", "-d", "--init", "--name", self.name + "-door", "--network", f"container:{self.name}", "-v", f"{STORE / 'door'}:/door", "python:3.13-slim", "python", "-c", CARRY)
    off = sorted({path.parent.name for path in FURB.glob("kits/*/kit.toml")} - {*ON})
    self.runs("mkdir -p /furb/kits && cat > /furb/furb.toml", f'model = "openrouter/{board.MODEL}/{board.EFFORT}"\n[kits.providers]\naccounts = [{{ name = "bench", of = "openrouter", url = "http://127.0.0.1:{PORT}/{trial}/v1" }}]\n[kits.compact]\nlimit = 1000000\nrest = 1000000\n' + "".join(f"[kits.{name}]\non = false\n" for name in off))
    self.runs('ln -sf /opt/furb/furb /usr/local/bin/furb; printf "\\nexport PATH=%s\\n" "$(printf %q "$PATH:$(bash -lc \'printf %s "$PATH"\')")" >> ~/.profile')  # a daemon takes the PATH of a login shell, and the tests have that of the image
    if own: docker("cp", own, f"{self.name}:/furb/kits/own")
    self.later = self.runs("""behind() { echo $(( $(git cat-file --batch-all-objects --batch-check='%(objecttype)' | grep -c '^commit') - $(git rev-list --count HEAD) )); }; later=$(behind)
if [ $later -gt 0 ]; then git for-each-ref --format='delete %(refname)' | grep -v "$(git symbolic-ref -q HEAD || echo no-branch)$" | git update-ref --stdin; git reflog expire --expire=now --all; git gc -q --prune=now; fi 2>&1 >/dev/null | tail -c 300 >&2; echo $later $(behind)""").split()  # no commit from behind the task stays, or its solution could lie there
    if self.later.pop() != "0": raise RuntimeError("a commit from behind the task is still in the image")
    self.runs('cp "$(git rev-parse --git-dir)/index" /root/.tree-of-the-start'); self.start = self.tree()
    self.on, self.verbs = self.has()
    if ("own" in self.on) != bool(own): raise RuntimeError(f"the kept functions are {'not ' * bool(own)}on")

  def runs(self, command, words="", most=600, ok=(0,), raw=False):
    got = subprocess.run(["docker", "exec", "-i", "-e", "FURB_HOME=/furb", "-e", "GIT_OPTIONAL_LOCKS=0", self.name, "timeout", "-k", "9", str(most), "bash", "-c", command], input=words.encode(), capture_output=True); self.code = got.returncode; text = got.stdout.decode(errors="replace")
    if ok and got.returncode not in ok: raise RuntimeError(f"{command[:160]}: exit {got.returncode}: {(text + got.stderr.decode(errors='replace'))[-500:]}")
    return got.stdout if raw else text
  def has(self, home="/furb"):
    """The kits and the names that a new session has in this home of furb."""
    said = self.runs(f"export FURB_HOME={home}; furb begin first > /dev/null && furb run first - ; furb end first > /dev/null", "import json\nprint('ON ' + json.dumps([sorted(kits), sorted(__builtins__)]))", ok=None); (self.kept / ("on.txt" if home == "/furb" else "on-own.txt")).write_text(said)
    return next((json.loads(line[3:]) for line in said.splitlines() if line.startswith("ON ")), ([], []))
  def loads(self, own):
    """Whether furb takes the kit in this folder, with each of its functions. It is asked in a home of its own, since a furb that runs sees a changed kit only some seconds later."""
    home = self.runs("home=$(mktemp -d); mkdir $home/kits; cp /furb/furb.toml $home; echo $home").strip(); docker("cp", own, f"{self.name}:{home}/kits/own"); on, verbs = self.has(home)
    return "own" in on and functions(ast.parse((own / "agent.py").read_text())).keys() <= {*verbs}
  def tree(self): return self.runs("export GIT_INDEX_FILE=/root/.tree-of-the-start; git add -A . && git write-tree").strip()
  def patch(self):
    """What changed, as a text that keeps each byte: where a file is no UTF-8, git writes all as binary, and so in ASCII."""
    words = f"git diff --binary {self.start} {self.tree()}"
    try: return self.runs(words, raw=True).decode()
    except UnicodeDecodeError: return self.runs(f"""at=$(git rev-parse --git-path info/attributes); mkdir -p "$(dirname "$at")"; touch "$at"; cp "$at" /tmp/attributes; printf '\\n* -diff\\n' >> "$at"; {words}; code=$?; cp /tmp/attributes "$at"; exit $code""", raw=True).decode()
  def ask(self, words, most, said):
    """The exit code of a turn, 124 when its clock cut it."""
    (self.kept / said).write_text(self.runs("furb begin main < /dev/null > /dev/null 2>&1; furb ask main - 2>&1", words, most, None)); return self.code
  def log(self):
    """The log of the session, copied out with what lies beside it, which holds its last rows."""
    at = self.runs("furb end main > /dev/null 2>&1; ls -t /furb/sessions/*/log", ok=None).split()
    for path in at:
      for end in "", "-wal": (self.kept / f"log{end}").unlink(missing_ok=True); subprocess.run(["docker", "cp", f"{self.name}:{path}{end}", self.kept / f"log{end}"], capture_output=True)
      with sqlite3.connect(self.kept / "log") as db:  # the session `first` has one too
        if db.execute("select 1 from sqlite_master where name = 'stands'").fetchone() and json.loads(db.execute("select said from stands").fetchone()[0])[0]["name"] == "main": return self.kept / "log"
    raise RuntimeError("the session left no log")
  def full(self):
    """Whether a program of this box was ended since the box had no memory left, which counts as how the session ended."""
    return subprocess.run(["docker", "inspect", "-f", "{{.State.OOMKilled}}", self.name], capture_output=True, text=True).stdout.strip() == "true"
  def ends(self): subprocess.run(["docker", "rm", "-f", self.name + "-door", self.name], capture_output=True)


def done(phase=None): return {row["trial"]: row for row in lines(STORE / "rows.jsonl") if not row.get("broken") and (not phase or row["phase"] == phase)}


def plays(trial, row, fact, own, after):
  """One run, all but its verdict. With `after` the session is asked what to keep, for the kit in that folder. What the machine, the network or the account ended is broken. All else counts as it ended: at its clock, by a refusal or by a fault of its session."""
  began, told = time.time(), math.inf; room = None; Meter.count.pop(trial, None); Meter.own.pop(trial, None)
  try:
    room = Room(fact, trial, own / "own" if own and (own / "own").exists() else None); face = (fact.get("interface") or "").strip()
    words = fact["problem_statement"].strip() + (f"\n\nHidden tests call this interface:\n\n{face}" if face and "no new interfaces" not in face.lower() else "")
    row |= {"later": room.later[0], "setup_s": round(time.time() - began)}; asked = time.time(); row["code"] = room.ask(words, TURN, "answer.txt"); row["s"] = round(time.time() - asked); row["clock"] = row["s"] >= TURN; asks = after and not row["clock"]
    if not asks: room.runs("furb end main > /dev/null 2>&1", ok=None)  # its clock ends only who waits for the session, and what goes on would change the files
    Meter.rests(trial); (room.kept / "model.patch").write_bytes(room.patch().encode())
    if asks: KEEPING.add(row["task"]); told = time.time(); row["keep_code"] = room.ask(KEEP, ASKED, "kept.txt"); KEEPING.discard(row["task"])
    log = room.log(); Meter.rests(trial); calls = [call for call in lines(STORE / "calls.jsonl") if call["trial"] == trial and call["t"] > began]; asked = [call for call in calls if "stray" not in call]; mine = [call for call in asked if call["t"] < told]
    for name, some in [("", mine)] + [("keep_", [call for call in asked if call["t"] >= told])] * bool(asks): row |= {f"{name}calls": len(some), f"{name}cuts": sum(bool(call.get("cut")) for call in some), **{f"{name}{key}": round(sum(call.get(key) or 0 for call in some), 7) for key in ("input", "cached", "output", "usd", "billed")}}
    row |= {"strays": len(calls) - len(asked), "first_usd": mine[0].get("usd") or 0 if mine else 0}; fails = [bool(call.get("error")) or call.get("status", 200) not in (200, 0) for call in mine]; said = (room.kept / "answer.txt").read_text()[-300:]
    if any(call.get("status") == 402 for call in calls): row["broken"] = "the bound of this machine, or the credit of the account, is reached"
    elif not mine: row["broken"] = f"it asked no model: {said}"
    elif fails[-1] and (not row["clock"] or all(fails[-2:])): row["broken"] = f"its last call failed: {mine[-1].get('status')} {str(mine[-1].get('error'))[:300]}"
    elif row["code"] >= 125 and not row["clock"] and not (row["code"] == 137 and room.full()): row["broken"] = f"docker ended its turn with {row['code']}: {said}"
    else:
      if had := own and (own / "own").exists() and functions(ast.parse((own / "own/agent.py").read_text())): row["used"] = sorted({node.id for one in programs(log, until=told) for node in ast.walk(one) if isinstance(node, ast.Name) and node.id in had})
      if after: row["keeps"] = keeps(log, told, own or after.parent / "0", after, {*room.verbs}, room.loads)
  except Exception as fault: row["broken"] = f"{type(fault).__name__}: {fault}"[:600]
  finally:
    KEEPING.discard(row["task"])
    if room: room.ends()
  if row.get("broken") and after: shutil.rmtree(after, ignore_errors=True)


def played(repo, id, phase, way, n, own, after=None):
  """One run with its verdict. It is played up to three times when it was broken, and one that only its judge failed is judged again and not played."""
  trial, fact = f"{id}.{way}.{n}", rows([id])[id]; patch = STORE / "runs" / trial / "model.patch"
  for _ in range(3):
    if (row := done().get(trial)) and (not after or after.exists()): return row
    last = [row for row in lines(STORE / "rows.jsonl") if row["trial"] == trial][-1:]
    if last and last[0].get("unjudged") and patch.exists(): row = {key: value for key, value in last[0].items() if key not in ("broken", "unjudged")}
    else:
      row = {"trial": trial, "repo": repo, "task": id, "phase": phase, "way": way, "n": n, "t": round(time.time()), "furb": FURB.name, "model": f"{board.MODEL}/{board.EFFORT}"}
      with Meter.share(): plays(trial, row, fact, own, after)
    if not row.get("broken"):
      try: row["judge"] = judged(fact, patch.read_bytes().decode()); row["solved"] = row["judge"]["ok"]
      except Exception as fault: row |= {"broken": f"the judge: {type(fault).__name__}: {fault}"[:600], "unjudged": True}
    note(STORE / "rows.jsonl", row); print(json.dumps(row), flush=True)
    if not row.get("broken"): return row
    if "is reached" in row["broken"]: break
  raise RuntimeError(f"{trial} was ended three times: {row['broken']}")


def drops(id):
  """Takes the image of a task away where the disk runs short, as on a machine of GitHub."""
  if shutil.disk_usage("/").free < 40e9: subprocess.run(["docker", "rmi", "-f", rows([id])[id]["image_name"]], capture_output=True)


def kits(repo, n): return STORE / "kits" / repo.replace("/", "__") / str(n)


def practice(repo, tasks, first):
  played(repo, tasks[0], "spread", "twin", 1, None)
  for n, id in enumerate(tasks[:first[0]], 1): played(repo, id, "practice", "practice", 1, kits(repo, n - 1) if n > 1 else None, kits(repo, n)); drops(id)


def sealed(repo, tasks, first, pool):
  """The ways of each task in turned order."""
  names, n = [*json.loads((TOP / "kept.json").read_text())], first[0]; foreign = names[(names.index(repo) + 1) % len(names)]
  for name in (repo, foreign):
    if not kits(name, n).exists(): sys.exit(f"{name} has not practised yet: no folder {kits(name, n)}")
  def one(job): at, id, turn = job; way = WAYS[turn]; return played(repo, id, "sealed", way, WAYS[:turn + 1].count(way), {"own": kits(repo, n), "none": None, "foreign": kits(foreign, n)}[way])
  for at, id in enumerate(tasks[PRACTICE:PRACTICE + first[1]]):
    list(pool.map(one, [(at, id, (at + k) % len(WAYS)) for k in range(len(WAYS))])); drops(id)


def play(phase, repos, first, beside, bound, free):
  tasks = json.loads((TOP / "kept.json").read_text()); repos = repos or [*tasks]
  if wrong := {*repos} - tasks.keys(): sys.exit(f"kept.json has no {', '.join(sorted(wrong))}")
  if not (FURB / "furb").exists() or b"\x7fELF" != (FURB / "furb").open("rb").read(4): sys.exit(f"{FURB} holds no furb for Linux: name the folder of a release by KEPT_FURB")
  if not free and bound < FREE: sys.exit(f"a real model needs --bound, the dollars that this machine may take in all: {FREE:.2f} at least, and as much more for each run beside another")
  (STORE / "door").mkdir(parents=True, exist_ok=True); (STORE / "door/meter").unlink(missing_ok=True); docker("pull", "-q", "python:3.13-slim")
  board.STORE, board.known = STORE, known; ruled = board.Meter; ruled.way, ruled.bound = "known-furb" if free else "furb", bound; ruled.key = None if free else board.paid(bound)
  ruled.spent = sum(call.get("billed") or call.get("usd") or 0 for call in lines(STORE / "calls.jsonl"))
  door = Door(str(STORE / "door/meter"), Meter); (STORE / "door/meter").chmod(0o666); threading.Thread(target=door.serve_forever, daemon=True).start()
  with concurrent.futures.ThreadPoolExecutor(beside) as pool:
    if phase == "practice": list(pool.map(lambda repo: practice(repo, tasks[repo], first), repos))
    else: [sealed(repo, tasks[repo], first, pool) for repo in repos]
  print(f"{phase}: {len(done())} runs stand, {ruled.spent:.2f} dollars in all")


def gather(runs):
  """Lays the rows, the kits and the logs of these runs at GitHub beside what lies here. The calls of each machine stay in a file of their own, since a bound counts the dollars of its own machine."""
  STORE.mkdir(parents=True, exist_ok=True)
  for run in runs:
    with tempfile.TemporaryDirectory() as at:
      subprocess.run(["gh", "run", "download", run, "-R", "uael/furb-bench", "-D", at], check=True)
      for pack in sorted(pathlib.Path(at).glob("*/share.tgz")):
        shutil.unpack_archive(pack, inside := pack.parent / "in"); have = lines(STORE / "rows.jsonl"); [note(STORE / "rows.jsonl", row) for row in lines(inside / "rows.jsonl") if row not in have]
        for part in "kits", "runs":
          if (inside / part).exists(): shutil.copytree(inside / part, STORE / part, dirs_exist_ok=True)
        if (inside / "calls.jsonl").exists(): shutil.copy(inside / "calls.jsonl", STORE / f"calls-{run}-{pack.parent.name}.jsonl")
  print(f"{len(done())} runs stand in {STORE}")


def table(over_=False):
  """The plan of the head, judged on what was played."""
  ran = [*done().values()]; of, tasks = collections.defaultdict(list), json.loads((TOP / "kept.json").read_text())
  for row in ran: of[row["repo"], row["task"], row["way"]].append(row)
  if twice := [trial for trial, n in collections.Counter(row["trial"] for row in lines(STORE / "rows.jsonl") if not row.get("broken")).items() if n > 1]: sys.exit(f"two machines played the same: {', '.join(twice)}")
  if len(those := {(row["furb"], row["model"]) for row in ran}) > 1: sys.exit(f"these runs are of more than one release or model: {sorted(those)}")
  if free := [row for row in ran if not row.get("usd")]: return print(f"{len(free)} of {len(ran)} runs asked no model that costs, {sum(row['solved'] for row in free)} of them solved, so there are no dollars to judge")
  log = lambda some: statistics.mean(math.log(row["usd"]) for row in some); paid = lambda phase: sum(row.get("usd", 0) + row.get("keep_usd", 0) for row in ran if row["phase"] == phase); share = lambda some: statistics.mean(row["solved"] for row in some)
  practised = [row for row in ran if row["phase"] == "practice"]; twins = [math.log(of[repo, id, "practice"][0]["usd"]) - log(some) for (repo, id, way), some in [*of.items()] if way == "twin" and of.get((repo, id, "practice"))]
  print(*sorted(those)[0]); print(f"practice: {sum(row['solved'] for row in practised)} of {len(practised)} solved, ${paid('practice'):.2f}, of which the messages took ${sum(row.get('keep_usd', 0) for row in practised):.2f}. Broken runs cost ${sum(row.get('usd', 0) + row.get('keep_usd', 0) for row in lines(STORE / 'rows.jsonl') if row.get('broken')):.2f} more and count in no result")
  moves = math.sqrt(statistics.mean(one * one for one in twins) / 2) if twins else 0; due = {(repo, id) for repo, some in tasks.items() for id in some[PRACTICE:PRACTICE + SEALED]}
  print(f"two equal runs: a standard deviation of {moves:.2f} in the log of the dollars of one run, by {len(twins)} pairs. The plan takes {SEALED} sealed tasks of each repository, {len(due)} in all")
  if ended := [row for row in lines(STORE / "rows.jsonl") if "is reached" in row.get("broken", "")]: print(f"the bound of a machine ended {len(ended)} runs in their middle, which were played anew: {', '.join(row['trial'] for row in ended)}")
  whole = sorted((repo, id) for repo, id in due if all(len(of.get((repo, id, way), ())) == WAYS.count(way) for way in {*WAYS}))
  rounds = next((n for n in range(SEALED) if any((repo, some[PRACTICE + n]) not in whole for repo, some in tasks.items())), SEALED)
  if rounds < SEALED and not over_: return print(f"{rounds} of {SEALED} rounds are whole. How the ways compare stays closed until all are, or by `table over` once money ended them")
  whole = sorted((repo, id) for repo, some in tasks.items() for id in some[PRACTICE:PRACTICE + rounds]); repos = sorted({repo for repo, _ in whole})
  for way in dict.fromkeys(WAYS): some = [row for repo, id in whole for row in of[repo, id, way]]; some and print(f"{way}: {sum(row['solved'] for row in some)} of {len(some)} solved for ${sum(row['usd'] for row in some):.2f}, {statistics.mean(row.get('first_usd', 0) for row in some):.4f} of it for the first call of a run, {sum(bool(row.get('clock')) for row in some)} met the clock, {sum(row.get('cuts', 0) for row in some)} replies were cut, and {sum(bool(row.get('used')) for row in some)} used a kept function")
  if len(repos) < 2: return print("fewer than two repositories have a whole sealed task, so nothing is judged")
  def spread(worth, some): return board.ends([statistics.mean(worth(repo, id) for name, id in some if name == repo) for repo in sorted({repo for repo, _ in some})]) if len({repo for repo, _ in some}) > 1 else [math.nan] * 3
  def over(one, other, some=whole, first=slice(None), second=slice(None)): return [math.exp(end) for end in spread(lambda repo, id: log(of[repo, id, one][first]) - log(of[repo, id, other][second]), some)]
  says = lambda what, got, some=whole: print(f"{what}: {got[0]:.2f} [{got[1]:.2f} {got[2]:.2f}] of the dollars, over {len(some)} tasks of {len({repo for repo, _ in some})} repositories")
  both = [(repo, id) for repo, id in whole if all(row["solved"] for way in ("own", "none") for row in of[repo, id, way])]
  own, alike = over("own", "none"), over("own", "none", both); says("own beside none", own); says("own beside none where all four runs solved", alike, both); says("foreign beside none", over("foreign", "none")); says("own beside foreign", over("own", "foreign")); says("none beside none", over("none", "none", first=slice(1), second=slice(1, 2)))
  solved = {way: sum(share(of[repo, id, way]) for repo, id in whole) for way in {*WAYS}}; fewer = solved["none"] - solved["own"]; points = spread(lambda repo, id: 100 * (share(of[repo, id, "own"]) - share(of[repo, id, "none"])), whole)
  print(f"solved of {len(whole)}: own {solved['own']:g}, none {solved['none']:g}, foreign {solved['foreign']:g}, and with none at the second try too {sum(any(row['solved'] for row in of[repo, id, 'none']) for repo, id in whole)}. Own beside none: {points[0]:+.1f} [{points[1]:+.1f} {points[2]:+.1f}] points")
  saved = statistics.mean(statistics.mean(row["usd"] for row in of[repo, id, "none"]) - statistics.mean(row["usd"] for row in of[repo, id, "own"]) for repo, id in whole)
  asked = sum(row.get("keep_usd", 0) for row in practised) / max(1, len({row["repo"] for row in practised}))
  print(f"the messages of one repository cost ${asked:.3f}, and " + (f"are paid after {asked / saved:.0f} tasks" if saved > 0 else "nothing is saved that pays for them"))
  if rounds < 3: print(f"{rounds} of {SEALED} rounds are whole, so the rule does not speak")
  else: print("The functions that earlier agents kept make a task cheaper:", "HOLDS" if own[2] < 1 and alike[0] < 1 and fewer <= len(whole) / 8 else "is REFUTED" if own[1] > 1 else "is NOT SHOWN")


if __name__ == "__main__":
  parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
  parser.add_argument("do", choices=("prove", "take", "practice", "sealed", "gather", "table")); parser.add_argument("what", nargs="?", default=""); parser.add_argument("--known", action="store_true")
  for name, kind, value in ("bound", float, 0), ("first", str, f"{PRACTICE},{SEALED}"), ("beside", int, 2): parser.add_argument("--" + name, type=kind, default=value)
  given = parser.parse_args()
  if given.do == "prove": prove(int(given.what or PRACTICE + SEALED))
  elif given.do == "gather": gather(given.what.split(","))
  elif given.do == "take": take()
  elif given.do == "table": table(given.what == "over")
  else: play(given.do, [one for one in given.what.split(",") if one], [*map(int, given.first.split(","))], given.beside, given.bound, given.known)
