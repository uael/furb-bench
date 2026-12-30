#!/usr/bin/env -S uv run -q --no-project --python 3.14 --with tiktoken python -I
"""One session carries a real repository through its next features, with no reset: furb with few kits beside Pi, judged by the public judge of SWE-Milestone.

  long.py prepare [repository,..]               fetch the benchmark, its images and what each repository needs with no network, and merge the known solutions into one chain for a session with no model
  long.py tools [repository,..]                 the tests of each repository in the closed room of a session, with no model
  long.py prove [repository,..]                 the judge on each feature by itself, as the benchmark gives it: a feature counts when its end is taken and its start refused
  long.py round <n> <harness,..> [repository,..]  until each harness carried each repository so many times. One that was stopped goes on at the feature at which it stood
  long.py judge [session,..]                    the verdict on each feature of each session that has none yet
  long.py again [session,..]                    each verdict once more, without the files that the known solution left there
  long.py there <repository:feature> <session,..>  both verdicts on one feature, and with end-gozero,start-gozero what `prove` asks, on a machine that .github/workflows/judge.yml begins: of the kind that the images were made for, so ten hours of a Mac are some minutes for each
  long.py table [arm,arm]                       what each feature cost, what it solved, and what that says, for the two harnesses of --label or for two arms, each as harness@label

It takes --model, --furb, --root, --label, --token and --at-once as bench.py does. With --model known furb alone plays, by the known solutions and at no cost. That and what has --label try stands in no table. LONG_BOUND names the dollars that all of it may cost, 10 when nothing does.
LONG_LIMIT names the tokens above which either harness shortens its past, by its own setting for that. Without it each does so as it ships.

The round of 28 December 2026, as it was written down before its first run:
- The benchmark is SWE-Milestone v1.0.2 (MIT, https://arxiv.org/abs/2603.13428): the features between two releases of seven repositories, each with a specification, what it rests on, and hidden tests. Its own judge gives each verdict, in its own images.
  What it asks of the container of an agent it gets here from a clone, by judge/docker, since both harnesses work on this Mac and not in an image for another processor.
- The repositories are the three of the seven with the smallest image: ripgrep in Rust, navidrome in Go with a page in React, go-zero in Go.
- The features of each are the smallest set of ten or more that one feature makes with all that it rests on, in the order of the graph, the older first. navidrome has nine in all, and all are played. That gives 31. One of ripgrep is played and not graded, as the benchmark says.
- Two sessions for each harness and repository, with Claude Sonnet 5.6 at medium effort for both. A request is the next message once the harness ended its turn, or after an hour. Its own work stays, nobody corrects it, and it hears nothing of the hidden tests.
- Pi is as it ships, with what lets it ask Claude on a subscription. furb has the kits that give it what Pi has too, and its own agents: the sign-in, what asks Claude, the rules of a folder, compaction and agents. All others are off, so this is not the furb of a first start.
- First question: does furb save on long work? The dollars of furb over those of Pi at each feature, each the mean of its two sessions, as the mean of the logs of these ratios. It HOLDS when the 95 % interval of that mean lies below 1 and furb solves at most three features fewer than Pi, over all sessions.
  It is REFUTED when the interval lies above 1. All else is NOT SHOWN.
- Second question: does that grow with length? A line through the same logs from the first feature of a session to its last, each repository against its own mean. It HOLDS when the 95 % interval of its change lies below 1, is REFUTED when it lies above, and is NOT SHOWN else.
- A feature whose own end the judge refuses, or whose start it takes, judges nobody: `prove` finds these with no harness. Its dollars count, since it was worked on.
- A turn that ended by a limit of the account or by the network is taken back and played again. Nothing else is, and each session counts, however it ends.
- Its price is some 85 dollars at list price, by what go-zero had cost both on an older furb. Before it passes 110 a person is asked.
- Repaired after it had begun, and nothing else of it: two sessions of Pi on navidrome ended before their first request and cost nothing, since the Node 20 of that repository stood first in its PATH. Pi starts there on the Node of the two others since then, and its commands keep the 20.
  A judge whose tests take no processor for five minutes begins anew since then: one of ripgrep stood for an hour at a lock of the layer that runs x86 programs on a Mac, with no test at fault.
- Counted a second time after its end, for both alike. The judge lays the work of a session over the known solution, so what a session wrote into a file of another name stands there twice, and nothing builds.
  `validate` of go-zero and a migration of navidrome ended six features of furb so. The benchmark wrote a step against this fault, docs/maintainers/residue-prune-spec.md of its judge, and has it off in its settings.
  `again` judges each feature with that step. The rule above goes by the first count.
- It says nothing of other models, of furb with all its kits, or of minutes: other work ran on this Mac beside it.

The second round, of 29 December 2026, as it was written down before its first run:
- In the first one furb shortened its past above 250,000 tokens, as it ships, and Pi never did, since it does so 16,384 tokens below what the model reads, a million. So nobody could say how much of the difference is furb and how much is that one number.
- The two halves that were missing, with all else as in the first round: Pi with LONG_LIMIT=250000, label 0ee7b7f56-250k, and furb with LONG_LIMIT=1000000, label 0ee7b7f56-600k, since furb never passes 0.6 of what its model reads. Two sessions of each on each repository, on the same versions of furb and of Pi.
- First question: does furb save when both shorten above 250,000? `table furb@0ee7b7f56,pi@0ee7b7f56-250k`. Second: does it when neither does so early? `table furb@0ee7b7f56-600k,pi@0ee7b7f56`. Each is judged as the first question above, by the interval and by the features solved.
- What the number alone does to each harness is told beside them, by its two arms, and decides nothing.
- Its price is some 70 dollars at list price, and it stops before 75.
- Judged on 30 December, both rounds alike: only machines of GitHub judge, since the images were made for them and a busy Mac had refused right work by its clock. They judge each feature of each session twice, and where the two differ a third decides. This rule was written when the first of these verdicts lay there already, and before any was counted by it.
  A feature that got both verdicts on one commit has its known solution judged six times more, and judges nobody if that is refused once. That was added when M020 had got both, before any answer to it was known. Three features came to it, and none was refused.
- A check of the numbers on 30 December found that the second count left its step on for the rest of its program, so most first verdicts of GitHub until then were made with it. None of these counts: each feature was judged twice anew for the first count, and each such verdict says `"sweeps": false`.
- The first machines of GitHub lacked the program that reads the tests of Rust, and a judge that ran no test said `not solved`. Both were repaired on 29 December, and no verdict from before counts.
- The count that stood in README.md from 29 December was made on the Mac and is replaced by this one: 21 of 46 for furb and 24 for Pi, and 24 and 22 with the step.
- What Pi pays for a summary of its past is in no dollar here, since what lets it ask Claude keeps no log of that request. Its sessions with LONG_LIMIT=250000 made 11.
"""
import concurrent.futures, csv, fcntl, importlib.util, json, math, os, pathlib, re, shutil, signal, statistics, subprocess, sys, threading, time

TOP = pathlib.Path(__file__).resolve().parent; spec = importlib.util.spec_from_file_location("bench", TOP / "bench.py"); bench = importlib.util.module_from_spec(spec); spec.loader.exec_module(bench)
HERE, BOUND, LONGEST, LIMIT = bench.STORE / "milestone", float(os.environ.get("LONG_BOUND", 10)), 3600, int(os.environ.get("LONG_LIMIT", 0))
RELEASE, HARNESS, RUST = "v1.0.2", "17a8f1593e172e26b36cea15e2b30fb9536c93f5", "1.88.0"  # the version of the benchmark, the commit of its judge, and the Rust of its image
FEW = ("providers", "memory", "compact", "agents")  # the kits of furb in this round
REPOS = {  # the name of each at the benchmark, what of it is judged, and what stands there with no network
  "ripgrep": ("BurntSushi_ripgrep_14.1.1_15.0.0", "crates/", "`cargo` works offline and has each crate that you need, and the tests run with the same Rust 1.88"),
  "navidrome": ("navidrome_navidrome_v0.57.0_v0.58.0", "adapters/, cmd/, conf/, consts/, core/, db/, log/, model/, persistence/, plugins/, scanner/, scheduler/, server/, ui/ and utils/", "the module cache of Go and ui/node_modules hold each package that you need, and the tests run with Go 1.24.4 and Node 20"),
  "gozero": ("zeromicro_go-zero_v1.6.0_v1.9.3", "core/, gateway/, internal/, rest/, tools/ and zrpc/", "the module cache of Go holds each package that you need, and the tests run with Go 1.19.13, or with the newer one that a specification names"),
}
FRAME = "Implement what the specification below asks in the repository of this folder, and commit it once it holds. More will follow in this session, each on what you built before. What you change in {} and in the build files at the top, such as go.mod or Cargo.toml, is judged by tests that you do not see. There is no network: {}.\n\n"
TRIES = {  # some tests of each, which hold before anybody worked
  "ripgrep": "cargo test -q --workspace --features pcre2", "gozero": "go build ./... && go test ./core/mapping/... ./core/breaker/... ./core/stores/sqlx/... ./rest/...",
  "navidrome": "go build -tags=netgo ./... && go test -tags=netgo ./core/... ./persistence/... ./plugins/... && cd ui && npx vitest run src/common src/utils",
}
bench.SPECS, PROOF = HERE / "requests", TOP / "proof.jsonl"  # what `prove` said of each feature, on the machines that judged the sessions
place = lambda: HERE / "tries.jsonl" if bench.given["model"] == "known" or bench.given["label"] == "try" else TOP / "long.jsonl"  # a try stands in no table
plain = bench.near


def near(task, home, tmp, app=None):
  """The environment of bench.py, with the compiler of Rust for ripgrep and the packages of Go from their cache. cargo locks its cache also when it only reads, so each room has a copy."""
  env = plain(task, home, tmp, app)
  if task == "ripgrep": return env | {"PATH": f"{rust()}:{env['PATH']}", "CARGO_HOME": str(app.parent / "cargo" if app else bench.BASE / "cargo"), "CARGO_NET_OFFLINE": "true", "CARGO_BUILD_JOBS": "4"}
  if task in REPOS: return env | {"GOPROXY": f"file://{bench.BASE}/go/pkg/mod/cache/download", "GOSUMDB": "off", "GOTOOLCHAIN": "local"} | ({"PATH": f"{bench.BASE}/node/node_modules/.bin:{env['PATH']}", "VITEST_MIN_FORKS": "1", "VITEST_MIN_THREADS": "1"} if task == "navidrome" else {})
  return env


def few(run):
  """furb with the kits of FEW alone, and the one that plays a script when no model is asked."""
  words, env = bench.furb(run); at = run.home / "furb/furb.toml"; off = sorted({path.parent.name for path in pathlib.Path(bench.given["root"] or pathlib.Path(bench.given["furb"]).parent, "kits").glob("*/kit.toml")} - {*FEW})
  bench.put(at, at.read_text() + "".join(f"[kits.{name}]\non = false\n" for name in off) + f"[kits.compact]\nlimit = {LIMIT}\nrest = {LIMIT}\n" * bool(LIMIT)); return words, env


def newer(run):
  """Pi on the Node that the other repositories give it. navidrome puts an older one first for its own tests, on which Pi does not start: the commands of Pi keep that one."""
  words, env = bench.pi(run)
  if LIMIT: bench.put(run.home / ".pi/agent/settings.json", {"compaction": {"reserveTokens": 1_000_000 - LIMIT}})  # it counts from the end of what the model reads
  if run.task != "navidrome": return words, env
  path = plain(run.task, run.home, run.room / "tmp", run.room / "app")["PATH"]; at = pathlib.Path(shutil.which("pi", path=path)).resolve().parents[1] / "install"
  return [shutil.which("node", path=path), str(at / "releases" / (at / "current-version").read_text().strip() / "node_modules/.bin/pi"), *words[1:]], env


bench.near, bench.HARNESSES = near, bench.HARNESSES | {"furb": few, "pi": newer}
rust = lambda: next((bench.BASE / "rustup/toolchains").glob(f"{RUST}-*/bin"))
workspace = lambda repo: HERE / "data" / REPOS[repo][0]
image = lambda repo, name: f"swe-milestone/{REPOS[repo][0].lower()}__{name.lower()}:{RELEASE}"


# What is played

def chosen(repo):
  """The features by the rule at the top, in the order in which they are asked."""
  table = lambda name: list(csv.DictReader(open(workspace(repo) / name))) if (workspace(repo) / name).exists() else []
  began = {row["id"]: row["start_time"] for row in table("milestones.csv")}; known = (workspace(repo) / "selected_milestone_ids.txt").read_text().split()
  links = [(row["source_id"], row["target_id"]) for name in ("dependencies.csv", "additional_dependencies.csv") for row in table(name) if {row["source_id"], row["target_id"]} <= {*known}]
  def rests(one): return {one}.union(*(rests(a) for a, b in links if b == one))
  left, order = min((those for one in known if len(those := rests(one)) >= 10), key=len, default={*known}), []
  while left: order.append(min((one for one in left if not any(b == one and a in left for a, b in links)), key=lambda one: (began[one], one))); left = left - {order[-1]}
  return order


def asked(repo): return [(one, FRAME.format(*REPOS[repo][1:]) + (workspace(repo) / "srs" / one / "SRS.md").read_text().strip() + "\n") for one in chosen(repo)]


def ungraded(repo):
  """The features that judge nobody: those that the benchmark names, and those for which its judge does not hold on this machine."""
  named = (path.read_text().split() if (path := workspace(repo) / "non-graded_milestone_ids.txt").exists() else [])
  return {*named} | {row["id"] for row in bench.lines(PROOF) if row["repo"] == repo and row["solved"] != (row["side"] == "end")}


def git(at, *words, ok=True, **env):
  who = {f"GIT_{one}_{what}": value for one in ("AUTHOR", "COMMITTER") for what, value in (("NAME", "dev"), ("EMAIL", "dev@example.com"))}
  got = subprocess.run(["git", "-C", str(at), *map(str, words)], capture_output=True, text=True, env=os.environ | who | {name: str(value) for name, value in env.items()})
  if ok and got.returncode: raise RuntimeError(f"git {words[:5]}: {got.stderr[-600:]}{got.stdout[-300:]}")
  return got.stdout.strip() if ok else got


def rewritten(at, tree, files):
  """A tree with other words in some of its files."""
  index = {"GIT_INDEX_FILE": at / ".git/other"}; git(at, "read-tree", tree, **index)
  for path, data in files.items():
    blob = subprocess.run(["git", "-C", str(at), "hash-object", "-w", "--stdin"], input=data, capture_output=True, check=True).stdout.decode().strip(); git(at, "update-index", "--cacheinfo", f"100644,{blob},{path}", **index)
  return git(at, "write-tree", **index)


def merged(repo):
  """The known solutions as one chain in `gold`, each merged on those before it, for a session that no model plays. It judges no judge: some were written on later packages than the ones that stand here."""
  at, source = HERE / "gold" / repo, HERE / "starts" / repo; shutil.rmtree(at, ignore_errors=True)
  at.mkdir(parents=True); git(at, "init", "-q", "-b", "main")
  if (source / ".git").exists(): git(at, "fetch", "-q", "--no-tags", source, "HEAD"); tree = git(at, "rev-parse", "FETCH_HEAD^{tree}")
  else: git(at, "add", "-A", ".", GIT_WORK_TREE=source, GIT_DIR=at / ".git"); tree = git(at, "write-tree")
  now = git(at, "commit-tree", tree, "-m", "start"); git(at, "tag", "begun", now)
  for one in chosen(repo):
    start, end = (f"milestone-{one}-{side}" for side in ("start", "end")); git(at, "fetch", "-q", "--no-tags", HERE / "gits" / repo / one, *[f"+refs/tags/{name}:refs/tags/{name}" for name in (start, end)])
    words = ["merge-tree", "--write-tree", "--name-only", "--no-messages", f"--merge-base={start}"]; got = git(at, *words, now, end, ok=False)
    if clash := got.stdout.split()[1:] if got.returncode else []: print(f"{repo} {one}: the known solution wins in {' '.join(clash)}", flush=True); got = git(at, *words, "-X", "theirs", now, end, ok=False)
    tree, shown = got.stdout.split()[0], lambda what: subprocess.run(["git", "-C", str(at), "show", what], capture_output=True, check=True).stdout
    if "Cargo.lock" in clash: tree = rewritten(at, tree, {"Cargo.lock": shown(f"{end}:Cargo.lock")})  # two of them merged by lines are none
    last, now = now, git(at, "commit-tree", tree, "-p", now, "-m", one); git(at, "tag", f"agent-impl-{one}", now); git(at, "tag", f"before-{one}", last)
  git(at, "checkout", "-q", "-f", now)


def brought(repo, *names):
  """The judge of the benchmark, its data, and these images of a repository."""
  run = lambda words, **more: subprocess.run(words, shell=isinstance(words, str), check=True, **more); HERE.mkdir(parents=True, exist_ok=True)
  if not (HERE / "harness").exists(): run(f"git clone -q https://github.com/DeepCommit-ai/SWE-Milestone.git harness && git -C harness checkout -q {HARNESS}", cwd=HERE)
  if not (HERE / "data").exists(): run(f"git clone -q --depth 1 -b {RELEASE} https://huggingface.co/datasets/DeepCommit-ai/SWE-Milestone-data data", cwd=HERE, env=os.environ | {"GIT_LFS_SKIP_SMUDGE": "1"})
  plan = {own.lower(): hub for hub, own in (row.split() for row in run(["uv", "run", "-q", "python", "-m", "harness.e2e.image_version", "pull-plan"], cwd=HERE / "harness", capture_output=True, text=True).stdout.splitlines() if len(row.split()) == 2)} if names else {}
  for own in (image(repo, name) for name in names):
    if subprocess.run(["docker", "image", "inspect", own], capture_output=True).returncode: run(["docker", "pull", "-q", "--platform", "linux/amd64", plan[own]]); run(["docker", "tag", plan[own], own])


def prepare(names=""):
  run = lambda words, **more: subprocess.run(words, check=True, capture_output=True, text=True, **more)
  def out_of(repo, name, path, to):
    if to.exists(): return
    brought(repo, name); to.parent.mkdir(parents=True, exist_ok=True)
    one = run(["docker", "create", "--platform", "linux/amd64", image(repo, name)]).stdout.strip(); run(["docker", "cp", "-q", f"{one}:{path}", to]); run(["docker", "rm", one])
  for repo in names.split(",") if names else REPOS:
    brought(repo)
    out_of(repo, "base-offline", "/testbed", HERE / "starts" / repo)
    for one in chosen(repo): out_of(repo, one, "/testbed/.git", HERE / "gits" / repo / one)
    merged(repo); based(repo); bench.put(bench.SPECS / repo / "instruction.md", asked(repo)[0][1]); print(f"{repo}: {len(chosen(repo))} features stand ready", flush=True)


def laid(repo, tag, at):
  shutil.rmtree(at, ignore_errors=True); at.mkdir(parents=True); subprocess.run(f"git -C '{HERE}/gold/{repo}' archive {tag} | tar -x -C '{at}'", shell=True, check=True); return at


def based(repo):
  """The folder in which each session begins, with one commit and no word of what comes, and what all known solutions need from the network."""
  at = laid(repo, "begun", bench.BASE / repo); subprocess.run("git init -q -b main && git add -A -f . && git -c user.name=dev -c user.email=dev@example.com commit -q -m start", shell=True, cwd=at, check=True); open_ = os.environ | {"GOPATH": str(bench.BASE / "go"), "GOFLAGS": "-modcacherw", "GOTOOLCHAIN": "local", "CARGO_HOME": str(bench.BASE / "cargo")}
  if repo == "ripgrep" and not (bench.BASE / "rustup").exists(): subprocess.run(["rustup", "toolchain", "install", RUST, "--profile", "minimal", "-c", "rustfmt", "-c", "clippy", "--no-self-update"], env=open_ | {"RUSTUP_HOME": str(bench.BASE / "rustup")}, check=True)
  if repo == "navidrome": (bench.BASE / "node").mkdir(exist_ok=True); subprocess.run("[ -d node_modules ] || npm install --no-audit --no-fund --prefix . node@20 > /dev/null", shell=True, cwd=bench.BASE / "node", check=True); subprocess.run(["npm", "ci", "--no-audit", "--no-fund"], cwd=at / "ui", env=open_ | {"PATH": f"{bench.BASE}/node/node_modules/.bin:{os.environ['PATH']}"}, stdout=subprocess.DEVNULL, check=True); subprocess.run(["npm", "run", "build"], cwd=at / "ui", env=open_ | {"PATH": f"{bench.BASE}/node/node_modules/.bin:{os.environ['PATH']}"}, stdout=subprocess.DEVNULL, check=True)  # Go embeds that page
  for tag in ("begun", *(f"agent-impl-{one}" for one in chosen(repo))):
    there = laid(repo, tag, HERE / "tmp" / repo)
    for file in there.rglob("go.mod"): subprocess.run(["go", "mod", "download"], cwd=file.parent, env=open_, check=True)
    if repo == "ripgrep": subprocess.run([rust() / "cargo", "fetch", "-q"], cwd=there, env=open_, check=True)
  shutil.rmtree(HERE / "tmp" / repo, ignore_errors=True)


# How it is played

class Session(bench.Run):
  """A harness that is asked one thing after the other in one room."""
  kept_room = property(lambda self: HERE / "rooms" / self.id)

  def opens(self):
    bench.clone(self.task, self.room / "app"); self.begins()
    if self.task == "ripgrep": bench.sh("cp", "-cR", bench.BASE / "cargo", self.room / "cargo", check=True)
    seal = HERE / "kept" / self.id; shutil.rmtree(seal, ignore_errors=True); seal.mkdir(parents=True); git(seal, "init", "-q", "-b", "main"); git(seal, "fetch", "-q", self.room / "app", "HEAD"); git(seal, "tag", "begun", "FETCH_HEAD"); git(seal, "update-ref", "refs/heads/main", "FETCH_HEAD")

  def begins(self):
    self.words, more = bench.HARNESSES[self.harness](self); self.env = near(self.task, self.home, self.room / "tmp", self.room / "app") | more
    if self.model in bench.CLAUDE: self.env |= {name: self.door for name in ("HTTPS_PROXY", "HTTP_PROXY", "https_proxy", "http_proxy")} | {"NO_PROXY": "localhost,127.0.0.1"}

  def told(self, text, said, first):
    """The seconds until the harness ended its turn on a message, or until its hour went."""
    began = time.time()
    if first: self.runs([*self.words[:-1], text], said, LONGEST)
    elif self.harness == "furb": self.runs(["bash", "-c", bench.ASKS, bench.given["furb"], text], said, LONGEST)
    else: self.runs([*self.words[:-2], "-c", "--", text], said, LONGEST)
    took = time.time() - began; bench.ended(self.room); return took

  def seals(self, one):
    """The folder as it stands, as one commit beside the room, whatever of it the harness committed. What git ignores stays out."""
    at = HERE / "kept" / self.id; there = {"GIT_WORK_TREE": self.room / "app", "GIT_DIR": at / ".git"}; git(at, "add", "-A", ".", **there)
    git(at, "update-ref", "refs/heads/main", git(at, "commit-tree", git(at, "write-tree"), "-p", "main", "-m", one)); git(at, "tag", "-f", f"agent-impl-{one}", "main")

  def cut(self):
    """Why the last turn ended by the account or the network, and not by the harness: its last answer is an error of these kinds."""
    ways = r"(?i)usage.limit|rate.?limit|out of (extra )?usage|hit your limit|limit.{0,20}resets|overloaded|quota|connection|network|timed? ?out|ECONN|ENOTFOUND|fetch failed|\b(429|5\d\d)\b"; last = ""
    for log in self.logs()[:1]:
      if self.harness == "furb": ends = [words for _, _, words in bench.told(log) if words[0] == "done" and words[1][:5] == "reply"]; last = str(ends[-1][3] or "") if ends and len(ends[-1]) > 3 else ""
      else: ends = [said for said in (json.loads(line).get("message") or {} for line in open(log, errors="replace") if '"message"' in line) if said.get("role") == "assistant"]; last = str(ends[-1].get("errorMessage") or "") if ends and ends[-1].get("stopReason") == "error" else ""
    return last[:300] if re.search(ways, last) else ""


def measured(run, before):
  """What a feature cost beside what stood before it, how much of the past its last request held, and how often that shrank by a third or more."""
  rows, now = bench.asks(run), bench.used(run); sizes = [row[0] for row in rows][max(0, before.get("calls", 0) - 1):]
  return {key: round(now[key] - before.get(key, 0), 7) for key in ("calls", "input", "cached", "output", "usd")} | {"context": sizes[-1] if sizes else 0, "packs": sum(b < a * 0.67 for a, b in zip(sizes, sizes[1:]))}, now


def tools(names=""):
  for repo in names.split(",") if names else REPOS:
    run = Session("furb", repo, "known"); run.opens(); began = time.time(); code = run.runs(["bash", "-c", TRIES[repo]], "tools.txt", 1800); bench.ended(run.room); shutil.rmtree(run.room)
    print(f"{repo}: exit {code} in {time.time() - began:.0f} s\n" + "\n".join((run.kept / "tools.txt").read_text(errors="replace").splitlines()[-(8 if code == 0 else 40):]), flush=True)


def steps(**wanted): return [row for row in bench.lines(place()) if "usd" in row and all(row[key] == value for key, value in wanted.items())]


def carried(harness, repo, port, name=""):
  """One session from its first feature to its last, or from where it stood."""
  run = Session(harness, repo, bench.given["model"], port, name); chain = asked(repo); mine = steps(run=name) if name else []; total = mine[-1]["total"] if mine else {}
  if mine: shutil.rmtree(run.room, ignore_errors=True); bench.sh("cp", "-cR", run.kept_room, run.room, check=True); run.begins()
  else: run.opens()
  for n, (one, text) in enumerate(chain, 1):
    if n <= len(mine): continue
    paid = sum(row["usd"] for row in steps()); dear = max((row["usd"] for row in steps(harness=harness, model=run.model)), default=1)
    if run.model != "known" and paid + 2 * dear > BOUND: return f"{run.id} waits before feature {n}: {paid:.2f} of {BOUND:g} dollars are spent"
    if not bench.online(threading.Event()): return f"{run.id} has no network"
    shutil.rmtree(run.kept_room, ignore_errors=True); run.kept_room.parent.mkdir(exist_ok=True); bench.sh("cp", "-cR", run.room, run.kept_room, check=True)
    if run.model == "known": (run.room / "known.patch").write_bytes(subprocess.run(["git", "diff", "--binary", f"before-{one}", f"agent-impl-{one}"], cwd=HERE / "gold" / repo, capture_output=True, check=True).stdout)
    took = run.told(text, f"{n:02}-said.txt", n == 1); cost, now = measured(run, total)
    if why := run.cut() or ("" if cost["calls"] or run.model == "known" else "it asked its model nothing: " + (run.kept / f"{n:02}-said.txt").read_text(errors="replace")[-300:]):
      bench.note(HERE / "taken-back.jsonl", {"run": run.id, "step": n, "why": why, "s": round(took), **cost}); shutil.rmtree(run.room, ignore_errors=True); bench.sh("cp", "-cR", run.kept_room, run.room, check=True); return f"{run.id} is back before feature {n}: {why}"
    run.seals(one); total = now; row = {"run": run.id, "t": round(time.time()), "harness": harness, "repo": repo, "model": run.model, "label": bench.given["label"], "version": bench.given["versions"][harness], "step": n, "of": len(chain), "id": one, "s": round(took, 1), **cost, "total": total}
    bench.note(place(), row); print(json.dumps({key: row[key] for key in ("run", "step", "id", "s", "usd", "calls", "context", "packs")}), flush=True)
  run.keeps("log")
  for part in (run.room, run.kept_room): shutil.rmtree(part, ignore_errors=True)
  return f"{run.id} is through"


def round_(count, harnesses, repos=""):
  names, model = harnesses.split(","), bench.given["model"]; port = bench.served(names); todo = []
  for n in range(int(count)):
    for repo in repos.split(",") if repos else REPOS:
      for harness in names:
        had = [*dict.fromkeys(row["run"] for row in steps(harness=harness, repo=repo, model=model, label=bench.given["label"]))]
        if n >= len(had): todo.append((harness, repo, port))
        elif len(steps(run=had[n])) < len(chosen(repo)): todo.append((harness, repo, port, had[n]))
  print(f"{len(todo)} sessions are left", flush=True); os.nice(int(os.environ.get("BENCH_NICE", 0)))
  def one(words):
    try: return carried(*words)
    except Exception as fault: return f"{words[0]} on {words[1]}: {type(fault).__name__}: {fault}"[:900]
  with concurrent.futures.ThreadPoolExecutor(int(bench.given["at-once"])) as side:
    for said in side.map(one, todo): print(said, flush=True)


# What it was worth

WAITS, STANDS = 30, 10  # seconds between two looks at a judge, and after how many of them with no processor it begins anew


def takes(pids):
  """How much of a processor the container of these processes takes, by its name."""
  rows = subprocess.run(["docker", "stats", "--no-stream", "--format", "{{.Name}} {{.CPUPerc}}"], capture_output=True, text=True).stdout.splitlines()
  return {name: float(re.sub(r"[^\d.]", "", share) or 0) for name, _, share in (row.partition(" ") for row in rows) if any(f"-{pid}-" in name for pid in pids)}


def verdict(repo, one, at, start, out, sweep=False):
  """The words of the public judge on the tag of a feature in a clone, by judge/verdict.py. The layer that runs an image for x86 on a Mac can stand for ever at a lock of its own, with every test in it: such a judge says nothing and begins anew, three times at most.
  One at a time on this machine, since each takes six cores: two at once held up all other work here.
  Only with `sweep` the judge takes away what the known solution left. That stood in the environment of the whole program once, so each later first count was a swept one."""
  env = {name: value for name, value in os.environ.items() if name != "SWE_MILESTONE_RESIDUE_PRUNE"} | ({"SWE_MILESTONE_RESIDUE_PRUNE": "1"} if sweep else {})
  turn = open(HERE / "judging", "w"); fcntl.flock(turn, fcntl.LOCK_EX)
  for _ in range(3):
    shutil.rmtree(out, ignore_errors=True); out.mkdir(parents=True); still = 0
    with open(out / "said.txt", "w") as said:
      judge_ = subprocess.Popen(["uv", "run", "-q", "--extra", "dev", "python", TOP / "judge/verdict.py", HERE, REPOS[repo][0], image(repo, "base-offline"), one, at, start, out], cwd=HERE / "harness", env=env, stdout=said, stderr=subprocess.STDOUT)
      while still < STANDS:
        try: judge_.wait(WAITS); break
        except subprocess.TimeoutExpired: pass
        pids = [judge_.pid, *map(int, subprocess.run(["pgrep", "-P", str(judge_.pid)], capture_output=True, text=True).stdout.split())]
        took = takes(pids); still = still + 1 if took and max(took.values()) < 1 else 0
      if still < STANDS: break
      for pid in reversed(pids): os.kill(pid, signal.SIGKILL)
      judge_.wait(); subprocess.run(["docker", "rm", "-f", *took], stdout=subprocess.DEVNULL)
      print(f"{repo} {one}: its judge stood still and begins anew", flush=True)
  if not (out / "verdict.json").exists(): raise RuntimeError(f"the judge gave no verdict on {one}: {(out / 'said.txt').read_text()[-600:]}")
  if not (got := json.loads((out / "verdict.json").read_text()))["stood"]: raise RuntimeError(f"the judge ran no test on {one}: {(out / 'said.txt').read_text()[-3000:]}")
  return got


def alone(repo, side):
  """Each feature by itself, as the benchmark gives it: its end, which the judge has to take, or its start, which he has to refuse."""
  if not (at := HERE / "alone" / side / repo).exists():
    at.parent.mkdir(parents=True, exist_ok=True); bench.sh("cp", "-cR", HERE / "gold" / repo, at, check=True)
    for one in chosen(repo): git(at, "tag", "-f", f"agent-impl-{one}", git(at, "commit-tree", f"milestone-{one}-{side}^{{tree}}", "-p", f"milestone-{one}-start^{{commit}}", "-m", one))
  return at


def prove(names=""):
  for repo, one, side in [(repo, one, side) for repo in (names.split(",") if names else REPOS) for one in chosen(repo) for side in ("end", "start")]:
    if any((row["repo"], row["id"], row["side"]) == (repo, one, side) for row in bench.lines(PROOF)): continue
    at = alone(repo, side); got = verdict(repo, one, at, git(at, "rev-parse", f"milestone-{one}-start^{{commit}}"), HERE / "verdicts" / side / repo / one); bench.note(PROOF, {"repo": repo, "id": one, "side": side, **got})
    print(f"{repo} {one}, {'its end' if side == 'end' else 'its start'}: {json.dumps(got)}" + ("" if got["solved"] == (side == "end") else "   JUDGES NOBODY"), flush=True)


def judge(names="", only=""):
  told = {(row["run"], row["step"]) for row in bench.lines(place()) if "solved" in row and "side" not in row}
  for row in steps():
    if (row["run"], row["step"]) in told or names and row["run"] not in names.split(",") or only and row["id"] != only: continue
    at = HERE / "kept" / row["run"]; got = verdict(row["repo"], row["id"], at, git(at, "rev-parse", "begun"), HERE / "verdicts" / row["run"] / row["id"])
    bench.note(place(), {"run": row["run"], "step": row["step"], "id": row["id"], **got}); print(row["run"], row["step"], row["id"], json.dumps(got), flush=True)


def again(names="", only=""):
  told = {(row["run"], row["step"]) for row in bench.lines(place()) if "swept" in row}
  for row in steps() if names else steps(model=bench.given["model"], label=bench.given["label"]):
    if (row["run"], row["step"]) in told or names and row["run"] not in names.split(",") or only and row["id"] != only: continue
    at = HERE / "kept" / row["run"]; got = verdict(row["repo"], row["id"], at, git(at, "rev-parse", "begun"), HERE / "verdicts" / f"{row['run']}-swept" / row["id"], sweep=True)
    bench.note(place(), {"run": row["run"], "step": row["step"], "id": row["id"], "swept": got}); print(row["run"], row["step"], row["id"], json.dumps(got), flush=True)


def there(feature, names, counts="first,swept"):
  """What one machine does: each session as nobody judged it yet, so one of an older round shows whether the machine says the same."""
  repo, one = feature.split(":"); brought(repo, "base-offline", one); place().write_text("".join(json.dumps(row) + "\n" for row in steps())); lost = []
  for name in names.split(","):
    if f"-{repo}" not in name: continue
    side = name.removesuffix(f"-{repo}")
    try:
      if side in ("end", "start"):  # as `prove`: a feature counts where its end is taken and its start refused
        at = HERE / "kept" / name; got = verdict(repo, one, at, git(at, "rev-parse", f"milestone-{one}-start^{{commit}}"), HERE / "verdicts" / name / one); bench.note(place(), {"run": name, "id": one, "side": side, **got}); print(name, one, json.dumps(got), flush=True)
      else:
        for count in counts.split(","): {"first": judge, "swept": again}[count](name, one)
    except RuntimeError as why: lost.append(name); print(name, why, flush=True)
  if lost: sys.exit(f"No verdict on {one} of {lost}")


T95 = {30: 2.042, 29: 2.045, 28: 2.048, 27: 2.052, 20: 2.086, 10: 2.228}  # of Student, by the degrees of freedom


def wide(free): return T95[max((one for one in T95 if one <= free), default=10)]


def mean95(values): half = wide(len(values) - 1) * statistics.stdev(values) / math.sqrt(len(values)); return [math.exp(statistics.mean(values) + side * half) for side in (0, -1, 1)]


def change95(points):
  """How many times the ratio is at the last feature what it is at the first, by the line through (place from 0 to 1, log of the ratio less the mean of its repository)."""
  sxx = sum((x - statistics.mean(x for x, _ in points)) ** 2 for x, _ in points); mx = statistics.mean(x for x, _ in points); slope = sum((x - mx) * y for x, y in points) / sxx; free = len(points) - 1 - len(REPOS)
  half = wide(free) * math.sqrt(sum((y - slope * (x - mx)) ** 2 for x, y in points) / free / sxx); return [math.exp(slope + side * half) for side in (0, -1, 1)]


def says(ends, also=True): return "HOLDS" if ends[2] < 1 and also else "is REFUTED" if ends[1] > 1 else "is NOT SHOWN"


def table(arms=""):
  names = arms.split(",") if arms else [f"{one}@{bench.given['label']}" for one in ("furb", "pi")]; rows = [row | {"harness": f"{row['harness']}@{row['label']}"} for row in steps(model=bench.given["model"])]; rows = [row for row in rows if row["harness"] in names]; told = {(row["run"], row["step"]): row for row in bench.lines(place()) if "solved" in row}; ratios, points, solved = [], [], dict.fromkeys(names, 0); mean = lambda these, key: statistics.mean(row[key] for row in these)
  asks = {(row["repo"], row["id"]): row["of"] for row in bench.lines(PROOF) if row["side"] == "end"}  # what does not build says nothing of how many were asked
  for repo in REPOS:
    print(f"\n| {repo} | " + " | ".join(f"{one}: dollars | context | solved | hidden tests" for one in names) + " |\n|---|" + "---|" * 4 * len(names)); own, free = [], ungraded(repo)
    for n, one in enumerate(chosen(repo), 1):
      these = {name: [row for row in rows if (row["repo"], row["harness"], row["step"]) == (repo, name, n)] for name in names}; cells = []
      for name, runs in these.items():
        ends = [told[key] for row in runs if (key := (row["run"], n)) in told]; solved[name] += sum(end["solved"] for end in ends) * (one not in free)
        cells += [f"{mean(runs, 'usd'):.2f}", f"{mean(runs, 'context') / 1000:.0f} k" + "*" * sum(row["packs"] for row in runs), "not graded" if one in free else f"{sum(end['solved'] for end in ends)} of {len(ends)}", f"{sum(end['own'] for end in ends)} of {len(ends) * asks.get((repo, one), 0)}"] if runs else [""] * 4
      if all(these.values()): own.append(((n - 1) / (len(chosen(repo)) - 1), math.log(mean(these[names[0]], "usd") / mean(these[names[1]], "usd"))))
      print(f"| {one} | " + " | ".join(cells) + " |")
    ratios += [y for _, y in own]; points += [(x, y - statistics.mean(y for _, y in own)) for x, y in own]
    for name in names:
      if whole := [these for run in {row["run"] for row in rows if (row["repo"], row["harness"]) == (repo, name)} if len(these := steps(run=run)) == len(chosen(repo))]: print(f"{name} on {repo}: {len(whole)} whole sessions, {', '.join(f'{sum(row['usd'] for row in these):.2f}' for these in whole)} dollars")
  print("\n* a compaction\n")
  if len(ratios) > 5:
    first, second = mean95(ratios), change95(points); print(f"{names[0]} over {names[1]} in dollars: {first[0]:.2f} [{first[1]:.2f} {first[2]:.2f}] on {len(ratios)} features. Solved: {solved[names[0]]} and {solved[names[1]]}. That the first saves on long work {says(first, solved[names[0]] >= solved[names[1]] - 3)}")
    print(f"From the first feature of a session to its last that becomes {second[0]:.2f} times as much [{second[1]:.2f} {second[2]:.2f}]. That it grows with length {says(second)}")
  swept = {(row["run"], row["step"]): row["swept"]["solved"] for row in bench.lines(place()) if "swept" in row}; graded = [row for row in rows if row["id"] not in ungraded(row["repo"])]
  if graded and all((row["run"], row["step"]) in swept for row in graded): print("Without the files that the known solution left there: " + ", ".join(f"{name} {sum(swept[row['run'], row['step']] for row in graded if row['harness'] == name)}" for name in names))
  print(f"{sum(row['usd'] for row in steps()):.2f} of {BOUND:g} dollars are spent")


if __name__ == "__main__":
  for kind in (signal.SIGTERM, signal.SIGINT, signal.SIGHUP): signal.signal(kind, bench.stopped)
  words, todo = [], sys.argv[1:]
  while todo:
    one = todo.pop(0)
    if one[:2] == "--" and one[2:] in bench.given and todo: bench.given[one[2:]] = todo.pop(0)
    else: words.append(one)
  bench.given |= {one: os.path.realpath(os.path.expanduser(bench.given[one])) for one in ("furb", "root") if bench.given[one]}
  {"prepare": prepare, "tools": tools, "prove": prove, "round": round_, "judge": judge, "again": again, "there": there, "table": table}.get(words[0] if words else "", lambda *_: sys.exit(__doc__))(*words[1:])
