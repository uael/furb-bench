"""Plays what kept.py keeps, when a run may begin and how the table judges, with no box and no model: uv run -q --no-project -p 3.14 try_kept.py [keeps|share|table]"""
import ast, contextlib, io, json, math, pathlib, sys, tempfile, threading, time
import kept

def keeps():
  """A function that Python refuses, or that calls one which the session deleted again, ended the whole run, and its agent was paid for nothing."""
  kept.programs = lambda log, since=0, until=math.inf: [ast.parse(text) for at, text in log if since <= at < until]
  def told(text, verbs=("bash",)):
    at = pathlib.Path(tempfile.mkdtemp(dir="/tmp")); (at / "0").mkdir(); got = kept.keeps([(5, text)], 1, at / "0", at / "1", {*verbs}, lambda own: bool(compile((own / "agent.py").read_text(), "own", "exec")))
    return got["kept"], got["left"]
  good = "async def tests(path):\n  return await bash(path)\n"
  assert told(good) == (["tests"], {})
  some, left = told(good + "def waits():\n  return await bash('ls')\ndef calls():\n  return waits()\n")
  assert some == ["tests"] and left.keys() == {"waits", "calls"} and all("'await' outside async function" in why for why in left.values()) and "its waits" in left["calls"], (some, left)
  helped = "def at_root():\n  return 1\n" + good + "def shows():\n  return at_root()\n"
  assert told(helped) == (["at_root", "shows", "tests"], {})
  assert told(helped + "del at_root\n") == (["tests"], {"at_root": "its name holds something else at the end", "shows": "only that session held at_root"}), told(helped + "del at_root\n")

def share():
  """The bound ended dear runs in their middle and they were played anew, which makes each way look cheaper than it is."""
  Meter, board = kept.Meter, kept.board.Meter; board.way, board.bound, board.spent = "furb", 2.5, 0
  began, ends = [], {name: threading.Event() for name in "abcd"}; faults = {}
  def run(name):
    try:
      with Meter.share(): began.append(name); ends[name].wait(10)
    except RuntimeError as fault: faults[name] = str(fault)
  def after(what):
    until = time.monotonic() + 5
    while not what() and time.monotonic() < until: time.sleep(0.01)
    assert what(), (began, faults, Meter.runs)
  those = {name: threading.Thread(target=run, args=name) for name in "abcd"}
  those["a"].start(); after(lambda: began == ["a"]); those["b"].start(); after(lambda: began == ["a", "b"])
  those["c"].start(); after(lambda: len(Meter.room._waiters) == 1); assert began == ["a", "b"]  # a third one waits, since no third dollar is free
  board.spent = 1.2; ends["a"].set(); those["a"].join(); after(lambda: len(Meter.room._waiters) == 1); assert began == ["a", "b"] and not faults  # 1.2 spent and b still under way
  ends["b"].set(); after(lambda: began == ["a", "b", "c"]); board.spent = 1.9; ends["c"].set(); those["c"].join()
  those["d"].start(); those["d"].join(5); assert began == ["a", "b", "c"] and "1.90 of the 2.50 dollars" in faults["d"], faults
  board.way = "known-furb"; board.bound = 0
  with Meter.share(): pass
  assert Meter.runs == 0

def table():
  """With four sealed tasks each the table went on to ask for six, and said for ever that the rule does not speak yet. And between two rounds it told how the ways compare, which nobody may see before the last one."""
  tasks = json.loads((kept.TOP / "kept.json").read_text())
  def says(own, lacks=0, solved=True, rounds=kept.SEALED, over=False):
    kept.STORE = pathlib.Path(tempfile.mkdtemp(dir="/tmp")); rows = []
    def row(repo, id, phase, way, n, usd, **more): rows.append({"trial": f"{id}.{way}.{n}", "repo": repo, "task": id, "phase": phase, "way": way, "n": n, "furb": "v", "model": "m", "usd": usd, "solved": True, **more})
    for at, (repo, some) in enumerate(tasks.items()):
      row(repo, some[0], "spread", "twin", 1, 0.1); row(repo, some[0], "practice", "practice", 1, 0.2, keep_usd=0.01)  # far above 0.20 in the log
      for k, id in enumerate(some[kept.PRACTICE:kept.PRACTICE + rounds]):
        for turn, way in enumerate(kept.WAYS): row(repo, id, "sealed", way, kept.WAYS[:turn + 1].count(way), (0.1 + 0.01 * k) * (own * (1 + 0.01 * at) if way == "own" else 1), **({"solved": solved} if way == "own" else {}))
    rows = rows[:len(rows) - lacks] + [{"trial": "x.practice.1", "broken": "the bound of this machine, or the credit of the account, is reached", "usd": 0.5, "phase": "practice"}]
    (kept.STORE / "rows.jsonl").write_text("".join(json.dumps(one) + "\n" for one in rows))
    with contextlib.redirect_stdout(said := io.StringIO()): kept.table(over)
    return said.getvalue()
  good = says(0.7); assert "HOLDS" in good and "over 40 tasks of 10 repositories" in good and "40 in all" in good and "ended 1 runs in their middle, which were played anew: x.practice.1" in good, good
  assert "is REFUTED" in says(1.3) and "is NOT SHOWN" in says(0.7, solved=False) and "is NOT SHOWN" in says(0.955)
  short = says(0.7, lacks=1); assert "3 of 4 rounds are whole. How the ways compare stays closed" in short and "own" not in short, short
  three = says(0.7, lacks=1, over=True); assert "HOLDS" in three and "over 30 tasks of 10 repositories" in three, three  # a round in part counts in no result
  two = says(0.7, rounds=2, over=True); assert "2 of 4 rounds are whole, so the rule does not speak" in two and "HOLDS" not in two, two

for name in sys.argv[1:] or ("keeps", "share", "table"): globals()[name](); print(name, "holds:", globals()[name].__doc__)
