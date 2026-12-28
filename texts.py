"""Does another text of furb make a real model do better? It plays the stories of texts.toml on two trees in turn, some runs each, and says how often each one held, what it took, and whether chance alone explains the difference. No test of furb asks a real model, since that costs: what only one shows is played here.

uv run -q --no-project -p 3.14 --with pyte python -B texts.py TREE OTHER --most DOLLARS [STORY].. [--runs 4] [--model sonnet] [--token FILE]
uv run -q --no-project -p 3.14 --with pyte python -B texts.py TREE --plant      a sentence that is missing in one text is seen, by a model that costs nothing

TREE is a folder of furb with its target/debug/furb, or FURB_PLAYED names the program. OTHER is a commit there, as HEAD, or another folder with a tree. Both are copied at the start, so no edit falls between two runs, and both run on that one program: a text that it no longer fits is red with each run.
--most is what the round may cost at list price: once so much is spent no run begins, and it counts for BENCH_BOUND as each run of bench.py does. Without a name it plays each story, which takes minutes and dollars: name the one that your change is for.
All of it runs behind the check/door.py of TREE, where no program can read a login. So the token goes in by the standard input, for the program `claude` alone, which the kit furb-claude-cli beside this folder asks.
It ends with 1 when TREE did worse and chance explains that in 1 of 20 draws at most. With 4 runs that takes 4 beside 0."""
import concurrent.futures, importlib.util, json, math, os, pathlib, re, shutil, sqlite3, statistics, subprocess, sys, tempfile, threading, time, tomllib

HERE = pathlib.Path(__file__).resolve().parent
given, words, todo = {"most": "", "runs": "4", "model": "sonnet", "token": "~/.config/furb/main.token"}, [], sys.argv[1:]
while todo:
  one = todo.pop(0)
  if one[:2] == "--" and one[2:] in given and todo: given[one[2:]] = todo.pop(0)
  else: words.append(one)
if len(words) < 2: sys.exit(__doc__)
TREE, OTHER, *names = words
TEXTS = tomllib.loads((HERE / "texts.toml").read_text())
if none := {*names} - {*TEXTS}: sys.exit(f"no story is named {', '.join(none)}. There are {', '.join(TEXTS)}")

if "DOOR" not in os.environ:
  spec = importlib.util.spec_from_file_location("bench", HERE / "bench.py"); bench = importlib.util.module_from_spec(spec); spec.loader.exec_module(bench)
  token = ""
  if OTHER != "--plant":
    if not given["most"]: sys.exit("Each run asks a real model: --most names the dollars that this round may cost, at list price")
    if (paid := bench.spent()) + float(given["most"]) > bench.BOUND: sys.exit(f"{given['most']} dollars more, and {paid:.2f} of {bench.BOUND:g} are spent: let BENCH_BOUND name another bound")
    print(f"It costs {given['most']} dollars at most, and {paid:.2f} of {bench.BOUND:g} are spent", flush=True)
    token = pathlib.Path(given["token"]).expanduser().read_text().strip()
  with subprocess.Popen([sys.executable, "-B", pathlib.Path(TREE).expanduser() / "check/door.py", sys.executable, "-B", __file__, *sys.argv[1:]], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True) as ran:
    ran.stdin.write(token + "\n"); ran.stdin.close()
    for line in ran.stdout:
      print(line, end="", flush=True)
      if usd := re.match(r"it took ([\d.]+) dollars", line): bench.note(bench.CALLS, {"trial": "texts", "t": round(time.time(), 2), "model": given["model"], "usd": float(usd[1])})
  sys.exit(ran.returncode)

sys.path.insert(0, str(pathlib.Path(TREE).expanduser().resolve() / "check"))
import play, tokens

TOKEN, KITS = sys.stdin.readline().strip(), [HERE.parent / "furb-claude-cli"]
here, took = threading.local(), []  # which text the play of this thread runs on and what it used, and the dollars of each run

class Seen(play.World):
  """A world on a text of its own, whose log is read before it goes."""
  def __init__(self, way="", kits=()):
    super().__init__(way, kits)
    self.env |= {"FURB_ROOT": str(here.text), "FURB_INTERPRETER": str(play.CACHE / "interpreter")}  # which a folder with the texts alone does not name
    if way == "bench":
      (self.at / "token").write_text(TOKEN)
      (self.home / "furb.toml").write_text(f'model = "{here.model}"\n[kits.providers]\naccounts = [{{ name = "bench", of = "claude", token = {{ file = "{self.at}/token" }} }}]\n' + "".join(f"[kits.{play.named(kit)}]\n" for kit in kits))
  def end(self):
    here.used = []
    for log in self.home.glob("sessions/*/log"):
      here.used += [one["used"] for one in tokens.replies(str(log))]
      db = sqlite3.connect(f"file:{log}?mode=ro", uri=True, timeout=20)
      here.faults += sum("Traceback (most" in str(tokens.whole(db, said)) for said, in db.execute("select said from log where kind = 'told' and json_extract(said, '$[1]') like 'reply%'"))
    took.append(sum(used.get("usd") or 0 for used in here.used))
    super().end()

play.World = Seen

def laid(which, at):
  """A tree of furb, as it is in a commit or in a folder now."""
  if (folder := pathlib.Path(which).expanduser()).is_dir(): return shutil.copytree(folder, at, symlinks=True, ignore=play.LEFT)
  at.mkdir()
  subprocess.run(f"git -C {play.root} archive {which} | tar -x -C {at}", shell=True, check=True)
  return at

def one(name, text, model, seed):
  """One run, or None once the dollars are spent: how many of how many it had right, why not, its seconds, and what it used."""
  if given["most"] and sum(took) >= float(given["most"]): return None
  here.text, here.model, here.used, here.faults, begun = text, model, [], 0, time.monotonic()
  why = play.play(STORIES[name], kits=KITS * (STORIES[name].way == "bench"))
  return not why, 1, why and why[0], time.monotonic() - begun, {word: sum(used.get(word) or 0 for used in here.used) for word in ("read", "written", "new", "out", "usd")} | {"replies": len(here.used), "faults": here.faults}

def chance(a, n, b, m):
  """How often a draw gives one of the two so many more, when both are equally good (Fisher, one side)."""
  if a * m < b * n: a, n, b, m = b, m, a, n
  return sum(math.comb(n, k) * math.comb(m, a + b - k) for k in range(a, min(n, a + b) + 1) if a + b - k <= m) / math.comb(n + m, a + b)

def verdict(rows):
  """What the runs of a story say of the open tree, `better`, `worse` or nothing, with the words for it."""
  (a, n), (b, m) = [(sum(run[0] for run in rows[side]), sum(run[1] for run in rows[side])) for side in ("now", "other")]
  odds, cheaper = chance(a, n, b, m), sum(x[4]["usd"] < y[4]["usd"] for x, y in zip(rows["now"], rows["other"]))
  so = "" if odds > 0.05 or a * m == b * n else "better" if a * m > b * n else "worse"
  return so, f"{so or 'no difference that these runs show'}: {a} of {n} beside {b} of {m}, which chance gives in {odds:.0%} of the draws. It was cheaper in {cheaper} of {len(rows['now'])} pairs"

def warm(text):
  """Lets furb make the memory in which agents of a new text begin. That takes a minute on a full machine, and each run finds it afterwards."""
  here.text, here.faults, end = text, 0, time.monotonic() + 180
  world = Seen()
  try:
    while not world.link_:
      try: world.link
      except play.Red as fault:
        if time.monotonic() > end: sys.exit(f"furb does not start on the text in {text}: {fault}\n{(world.home / 'faults').read_text()[-900:]}")
  finally: world.end()

def compared(names, texts, model, runs):
  """All runs, in pairs that begin side by side, so the load of the machine falls on both."""
  for text in texts.values(): warm(text)
  tasks = [(name, side, run) for run in range(1, runs + 1) for name in names for side in [*texts][::1 - run % 2 * 2]]
  with concurrent.futures.ThreadPoolExecutor(4) as pool: got = dict(zip(tasks, pool.map(lambda task: one(task[0], texts[task[1]], model, task[2]), tasks)))
  whole = {name: [run for run in range(1, runs + 1) if all(got[name, side, run] for side in texts)] for name in names}
  if short := [f"{name} {len(those)} of {runs}" for name, those in whole.items() if len(those) < runs]: print("the dollars ended before the runs did:", ", ".join(short))
  return {name: {side: [got[name, side, run] for run in those] for side in texts} for name, those in whole.items() if those}

def told(name, rows):
  middle = lambda side, get: statistics.median(map(get, rows[side]))
  lines = [f"{name}: {verdict(rows)[1]}"]
  for side in rows:
    lines.append(f"  {side:5} " + ", ".join(f"{what} {middle(side, lambda run: run[4][word]):{how}}" for what, word, how in (("replies", "replies", ".0f"), ("raised", "faults", ".0f"), ("read", "read", ",.0f"), ("written", "written", ",.0f"), ("out", "out", ",.0f"), ("$", "usd", ".3f"))) + f", {middle(side, lambda run: run[3]):.0f} s at the median")
    lines += [f"    run {n}: {why}" for n, (_, _, why, *_) in enumerate(rows[side], 1) if why]
  return "\n".join(lines)

SAYS = "Ask what code cannot decide."
STORIES = {name: play.Story(name, text) for name, text in TEXTS.items()}
STORIES["planted"] = play.Story("planted", f'''dx real 1 | A model that does right only with a sentence of the engine
file ../m/model.py def reply(ask): yield "say(" + repr("verdict: " + ("right" if {SAYS!r} in ask["system"] else "wrong")) + ")\\\\n"\\n
say Go
see/20 verdict:
see/1 verdict: right''')

def planted():
  with tempfile.TemporaryDirectory() as at:
    texts = {"now": laid(play.root, pathlib.Path(at, "now")), "other": laid(play.root, pathlib.Path(at, "other"))}
    for path in (texts["other"] / "crates/furb-agent/text").glob("engine*.py"): path.write_text(path.read_text().replace(SAYS, ""))
    rows = compared(["planted"], texts, "", 4)
    turned = {"planted": {"now": rows["planted"]["other"], "other": rows["planted"]["now"]}}
  if (seen := (verdict(rows["planted"])[0], verdict(turned["planted"])[0], verdict({side: rows["planted"]["now"] for side in texts})[0])) != ("better", "worse", ""): return f"it says {seen} of a text that is better, worse and the same:\n{told('planted', rows['planted'])}"
  if any(run[4]["replies"] != 1 for runs in rows["planted"].values() for run in runs): return f"it counts no reply:\n{told('planted', rows['planted'])}"

if __name__ == "__main__":
  if OTHER == "--plant": sys.exit(bool(fault := planted()) | bool(print(fault or "the plants are seen: a text that lacks a sentence is worse in 4 of 4 runs, and the same text is no better")))
  with tempfile.TemporaryDirectory() as at:
    rows = compared(names or [*TEXTS], {"now": laid(play.root, pathlib.Path(at, "now")), "other": laid(OTHER, pathlib.Path(at, "other"))}, given["model"], int(given["runs"]))
  print(*(told(name, one) for name, one in rows.items()), f"it took {sum(took):.3f} dollars", sep="\n")
  sys.exit(any(verdict(one)[0] == "worse" for one in rows.values()))
