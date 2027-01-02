"""The charts and the tables of each round in README.md, made from the recorded runs.

  uv run -q --no-project measured.py --write   draws the charts and writes each block of README.md between its two marks
  uv run -q --no-project measured.py           says what differs from the recorded runs, and ends with 1

GitHub shows the file that fits: light or dark by the theme of the reader, narrow on a phone, where the wide one would be too small to read."""
import json, re, subprocess, sys
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ROUNDS = {  # the start of the names of its charts, then each model: its name, the labels of the runs that count, or none for each run, and who stands beside furb
  "measured": {"sonnet": ("Claude Sonnet 5.6", "round1,round2", "pi"), "sol": ("GPT-6.2 Sol", "round1,round2", "pi")},
  "ten": {"sonnet": ("Claude Sonnet 5.6", "v0.5.0", "claude", "pi"), "opus": ("Claude Opus 5.6", "v0.5.0", "claude", "pi"), "astra": ("GPT-6.3 Astra", "", "codex")}}
AGENTS = {"furb": "furb", "claude": "Claude Code", "pi": "Pi", "codex": "Codex"}
MARKS = "<!-- {} by measured.py -->\n", "<!-- end of {} -->"
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"
INKS = {"": dict(text="#1f2328", quiet="#59636e", empty="#d1d9e0", furb="#7c3aed", other="#818b98"),
        "-dark": dict(text="#f0f6fc", quiet="#9198a1", empty="#3d444d", furb="#a78bfa", other="#8b949e")}


def measured(models):
  """Each model with its agents, as `bench.py table` counts them: [name, [[agent, version, solved, runs, dollars, replies]]]."""
  made, every = [], [json.loads(line) for line in (ROOT / "runs.jsonl").read_text().splitlines()]
  if twice := len(every) - len({row["run"] for row in every}): raise SystemExit(f"runs.jsonl holds {twice} runs twice")  # as when rows of another machine are added that stood here already
  for model, (name, label, *beside) in models.items():
    version = lambda key: " and ".join(sorted({re.search(r"\d+(\.\d+)+", row["version"])[0] for row in every if (row["harness"], row["model"]) == (key, model) and (not label or row["label"] in label.split(","))}))
    said = subprocess.run(["uv", "run", "-q", "--no-project", "-p", "3.14", "python", "-I", "bench.py", "table", "--model", model, "--label", label], cwd=ROOT, text=True, capture_output=True); said = said.stdout + said.stderr
    table = [[cell.strip() for cell in line.strip("| ").split("|")] for line in said.split("\n\n")[0].splitlines() if line.startswith("|")]
    found = {row[0]: dict(zip(table[0], row)) for row in table if len(row) == len(table[0]) and re.fullmatch(r"\d+ of \d+", row[1])}
    if lacks := {"furb", *beside} - {*found}: sys.exit(f"the recorded runs on {model} lack {', '.join(lacks)}: {said[-600:]}")
    made.append([name, [[AGENTS[key], version(key), *map(int, found[key]["solved"].split(" of ")), float(found[key]["dollars"]), int(found[key]["calls"])] for key in ("furb", *beside)]])
  return made


def words(row): return [f"{row[2]} of {row[3]}", f"${row[4]:.2f}", f"{row[5]}"]


def chart(models, ink, narrow):
  """One SVG. Each column has one scale for all models, so that any two bars of it compare."""
  most = [1, *[max(row[at] for _, rows in models for row in rows) for at in (4, 5)]]
  if narrow: width, step, starts, long, size = 360, 36, (92, 188, 284), (76, 76, 76), 12
  else: width, step, starts, long, size = 840, 26, (176, 412, 648), (140, 150, 140), 14
  out, y = [], 14
  def text(x, y, said, fill="text", weight=400, size=size): out.append(f'<text x="{x:g}" y="{y}" fill="{ink[fill]}" font-weight="{weight}" font-size="{size}">{escape(said)}</text>')
  def bar(x, y, wide, high, fill): out.append(f'<rect x="{x:g}" y="{y:g}" width="{wide:.1f}" height="{high}" rx="2" fill="{ink[fill]}"/>')
  for x, said in zip(starts, ("Solved", "Cost", "Replies")): text(x, y, said, "quiet", size=size - 1 + narrow)
  for name, rows in models:
    y += 34
    text(0, y, name, weight=600)
    out.append(f'<path d="M0 {y + 9}H{width}" stroke="{ink["empty"]}"/>')
    y += 6 if narrow else 5
    for row in rows:
      y += step - 8 if row is rows[0] and narrow else step
      own, weight = ("furb", 600) if row[0] == "furb" else ("other", 400)
      text(0, y, row[0] if narrow else f"{row[0]} {row[1]}", weight=weight)
      high, top = (4, y + 7) if narrow else (12, y - 11)
      bar(starts[0], top, long[0], high, "empty")
      for n, (said, part) in enumerate(zip(words(row), (row[2] / row[3], row[4], row[5]))):
        wide = max(2, long[n] * part / most[n])
        bar(starts[n], top, wide, high, own)
        text(starts[n] + (0 if narrow else (wide if n else long[0]) + 7), y, said, weight=weight)
    y += 8
  y += 32 if narrow else 24
  for said in ("Cost and replies are averages for each task.", "There a shorter bar is better.") if narrow else ("Cost and replies are averages for each task, so a shorter bar is better.",): text(0, y, said, "quiet", size=12); y += 17
  return f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{y - 11}" viewBox="0 0 {width} {y - 11}" font-family="{FONT}"><title>What was measured</title>\n' + "\n".join(out) + "\n</svg>\n"


def block(called, models):
  """What README.md shows of a round: the chart that fits, and the same numbers as a table for who cannot see it."""
  told = " ".join(f"{name}: " + ", ".join(f"{row[0]} solved {said[0]} for {said[1]} and {said[2]} replies" for row in rows for said in [words(row)]) + "." for name, rows in models)
  sources = [("(max-width: 767px) and (prefers-color-scheme: dark)", "-narrow-dark"), ("(max-width: 767px)", "-narrow"), ("(prefers-color-scheme: dark)", "-dark")]
  picture = "<picture>" + "".join(f'<source media="{when}" srcset="{called}{which}.svg">' for when, which in sources) + f'<img src="{called}.svg" alt="{escape(told)}"></picture>'
  rows = [f"| {name if row is those[0] else ''} | " + " | ".join([f"{row[0]} {row[1]}", *words(row)]) + " |" for name, those in models for row in those]
  return f"{picture}\n\n<details>\n<summary>The same numbers as a table</summary>\n\n| Model | Agent | Solved | Cost | Replies |\n|---|---|---|---|---|\n" + "\n".join(rows) + f"\n\n</details>\n"


def made():
  """Each file as the runs say it: the charts of each round, and README.md with their blocks."""
  files, page = {}, (ROOT / "README.md").read_text()
  for called, models in ROUNDS.items():
    began, ended = (mark.format(called) for mark in MARKS)
    if page.count(began) != 1 or page.count(ended) != 1: sys.exit(f"README.md lacks the two marks between which the numbers of {called} stand: {began}{ended}")
    counted = measured(models)
    files |= {f"{called}{narrow}{dark}.svg": chart(counted, ink, bool(narrow)) for narrow in ("", "-narrow") for dark, ink in INKS.items()}
    page = page[:page.index(began)] + began + block(called, counted) + page[page.index(ended):]
  return files | {"README.md": page}


def late(files):
  """Those of these files that stand otherwise in the repository."""
  return {name: text for name, text in files.items() if not (ROOT / name).exists() or (ROOT / name).read_text() != text}


if __name__ == "__main__":
  late = late(made())
  if "--write" in sys.argv:
    for name, text in late.items(): (ROOT / name).write_text(text)
    print("made " + (", ".join(late) or "nothing: all of it is as the runs say"))
  elif late: sys.exit("not as the recorded runs say: " + ", ".join(late) + ". Make them by uv run -q --no-project measured.py --write")
