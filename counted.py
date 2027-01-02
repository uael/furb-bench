#!/usr/bin/env -S uv run -q --no-project --python 3.14 --with tiktoken python -B
"""Shows what the dollars of a round are made of, a row for each request, with no text in it, so that a stranger adds up the same sums.
It takes its prices from bench.py, so it needs Python 3.14. `./counted.py` begins it with the right one where uv is installed.

  counted.py of LABEL FILE    write the requests of the runs of a label, on the machine whose store holds them
  counted.py FILE             add them up by the list of prices, for each run and each harness: what the provider counted, and all of it

`by` says who counted a request. `provider`: its tokens are those of the answer. `reckoned`: the harness stopped it, and no provider says what a stopped reply wrote. Then `output` is the larger of two: the tokens of the text that came, and its seconds at the fastest speed of a finished reply of that run. Of Claude its input is still that of the provider. Of ChatGPT it is not: then it read what the next known request read, and had from the cache what the known one before it had read. So a reckoned request is rather too dear than too cheap. `hour` are the tokens that Claude keeps for an hour, which cost more. The question that furb gets once its work is judged is left out, as in `usd` of runs.jsonl."""
import collections, json, pathlib, re, sys, types
import bench


def dollars(one): return bench.price(one["model"], one["input"], one["cached"], one["output"]) + one.get("hour", 0) * bench.rate(one["model"], one["input"])[0] * 0.6e-6


def told(kept):
  """The replies of a run of furb in their order: when each began and ended, its text, what the provider said, and whether it was stopped."""
  found = []
  for log in kept:
    said = bench.told(log); own = max(row for row, _, words in said if words[0] == "created"); mine = {}
    for row, at, words in said:
      if words[0] == "reply" and row >= own: mine[f"reply{row}"] = types.SimpleNamespace(began=at, ended=at, text="", used=None, cut=True)
      elif words[0] == "done" and words[1] in mine: one = mine[words[1]]; one.ended, one.text, one.used, one.cut = at, (words[2] or [""])[0] or "", (words[2] or [0, 0, None])[2], bool(words[3:] and words[3])
      elif words[0] == "stop" and words[-1] in mine and mine[words[-1]].used is None: mine[words[-1]].ended = at
    found += mine.values()
  return sorted(found, key=lambda one: one.began)


def requests(row):
  """The requests of one run."""
  kept = sorted(path for path in (bench.STORE / "runs" / row["run"]).glob("log*") if re.fullmatch(r"log\d*", path.name)); by = lambda who, *n, **more: {"run": row["run"], "harness": row["harness"], "model": row["model"], "by": who, **dict(zip(("input", "cached", "output"), n)), **more}
  calls = sorted((c for c in bench.lines(bench.CALLS) if c["trial"] == row["run"] and c.get("status") == 200 and c["t"] > row["t"] - 1), key=lambda c: c["t"]) if row["model"] not in bench.KEEPS else []
  if row["harness"] != "furb":
    if calls: return [by("reckoned" if c.get("derived") or not c.get("input") else "provider", c["input"], c["cached"], c["output"]) for c in calls]
    return [by("provider", *one[:3], **{"hour": one[3]} if one[3] else {}) for one in bench.asks(types.SimpleNamespace(model=row["model"], harness=row["harness"], id=row["run"], home=pathlib.Path("/nonexistent"), logs=lambda: kept))]
  replies = told(kept)
  if row["model"] in bench.KEEPS:
    if lacks := sum(one.used is None for one in replies): sys.exit(f"{row['run']}: of {lacks} replies nobody counted the input")
    pace = [(one.used["out"], one.ended - one.began) for one in replies if not one.cut]; all_ = [(one, [sum(one.used.get(k) or 0 for k in ("read", "written", "new")), one.used.get("read") or 0], one.used["out"]) for one in replies]
  else:
    free, all_ = [*calls], []
    for one in replies:
      near = min(free, key=lambda c: abs(c["t"] - one.began), default=None)
      if near and abs(near["t"] - one.began) < 3: free.remove(near)
      else: near = None
      one.cut = not near or bool(near.get("derived")); all_.append([one, [near["input"], near["cached"]] if near else None, near["output"] if near else 0]); one.took = near["s"] - (near.get("first_s") or 0) if near else one.ended - one.began
    if early := [c for c in free if c["t"] < replies[-1].ended - 1]: sys.exit(f"{row['run']}: {len(early)} requests belong to no reply")
    pace = [(wrote, one.took) for one, _, wrote in all_ if not one.cut]; whole = [read for one, read, _ in all_ if read and not one.cut]
    for n, (one, read, _) in enumerate(all_):
      if read: continue
      later, before = ([r for o, r, _ in some if r and not o.cut] for some in (all_[n:], all_[:n])); new = (later or whole[-1:])[0][0]; all_[n][1] = [new, min(new, max(0, before[-1][0] - 11)) if before else 0]
  fast = max((wrote / max(s, 1) for wrote, s in pace if wrote > 300), default=max(wrote / max(s, 1) for wrote, s in pace))
  return [by("reckoned", *read, max(wrote, bench.size(one.text), round(fast * (getattr(one, "took", 0) or one.ended - one.began))), s=round(one.ended - one.began, 1)) if one.cut else by("provider", *read, wrote) for one, read, wrote in all_]


if __name__ == "__main__":
  if sys.argv[1:2] == ["of"] and len(sys.argv) == 4:
    runs = [row for row in bench.lines(bench.RUNS) if row.get("label") == sys.argv[2] and not row.get("broken")] or sys.exit(f"no run has the label {sys.argv[2]}")
    rows = [one for row in runs for one in requests(row)]; pathlib.Path(sys.argv[3]).write_text("".join(json.dumps(one) + "\n" for one in rows))
    for row in runs:  # what the bench counted holds no more than this, or a request is missing here
      if (mine := sum(dollars(one) for one in rows if one["run"] == row["run"])) < row["usd"] - 1e-3: print(f"FAULT {row['run']}: {mine:.4f} dollars of its {row['usd']:.4f}", file=sys.stderr)
  elif len(sys.argv) != 2: sys.exit(__doc__)
  sums = collections.defaultdict(lambda: [set(), 0, 0, 0.0, 0.0])
  for one in bench.lines(pathlib.Path(sys.argv[-1])):
    for key in ((one["model"], one["harness"], ""), (one["model"], one["harness"], one["run"])):
      its = sums[key]; its[0].add(one["run"]); its[1] += 1; its[2] += one["by"] == "reckoned"; its[3] += dollars(one) * (one["by"] == "provider"); its[4] += dollars(one)
  print("| model | harness | run | requests | of them reckoned | dollars that the provider counted | dollars with the reckoned |\n|---|---|---|---|---|---|---|")
  for (model, harness, run), (runs, n, cut, sure, all_) in sorted(sums.items()): print(f"| {model} | {harness} | {run or f'all {len(runs)}'} | {n} | {cut} | {sure:.4f} | {all_:.4f} |")
