#!/usr/bin/env -S uv run -q --no-project --python 3.14 --with tiktoken python -I
"""Plays the same real tasks in furb, Claude Code, Codex and Pi, on one model, and says what each used and whether hidden tests pass.

  bench.py prepare [harness,..] [--tasks a,b]    fetch the tasks, clone each with what it needs and install what these harnesses lack, then prove its judge: the known solution passes, no change fails
  bench.py smoke <harness,..> [option]..         one tiny task in each harness: it reaches the model, works alone and ends. With --model known it costs nothing
  bench.py play <rounds> <harness,..> [option].. play each task in each harness until it has so many runs, side by side, and add a line for each to runs.jsonl
  bench.py finish <run>..                        judge a run whose harness ended while this program was stopped
  bench.py table [option]..                      a row for each harness, as Markdown, what furb takes over what each other takes, and on what it loses. With --label it counts the runs of that label alone, or of several as round1,round2
  bench.py rejudge <n> <run>..                   the hidden tests again on what each run left, n times in turn. A test that held at one play counts as held, and the line of the run says so
  bench.py why <run>..                           how late the first request of a run of furb left, what each of its agents took, where its tokens went by cause, and what its agent said held it up
  bench.py clock <run>..                         each reply of a run by the seconds since its start, with what it read from the cache, wrote to it and said
  bench.py parts <run>..                         what the last request of a run on astra holds, in tokens: its rules, its tools, what the model wrote, what it read
  bench.py turns <run> [turn]..                  each turn of that request with its tokens and how many stood there already, or these turns whole
  bench.py lend <port> --token <f>                lets the bench on another machine of this person ask by the logins of this one, which never leave it

Options: --model haiku|sonnet|opus|astra|sol|luna|known, --tasks a,b, --at-once 6, --furb <program>, --root <the tree of that program, where it is no installed one>, --label <word>, --kits <those of furb that are on, and no other>, --token <file>, --login <file>, --lent <machine:port>

haiku, sonnet, which is taken when --model names none, and opus are the models of Claude at medium effort on a subscription, by the token that --token names. Their tokens stand in what each harness keeps.
astra is GPT-6.3 Astra, sol GPT-6.2 Sol and luna GPT-6 Luna, at medium effort on a subscription of ChatGPT. Each harness asks the meter of this program, which alone holds the login that --login names, sets the model and the effort, and counts each call in calls.jsonl.
known is no model: furb alone plays it, by its kit scripted, and it gives the known solution of each task. So it proves furb, its room, its log and the judge with no cost, and its runs stand in the store and in no table.
Dollars are those of the list of prices, also where a subscription pays. No round begins that could pass BENCH_BOUND of them in all, which is 10 when nothing names it.
--lent names the machine with the logins, as the furb of this one knows it, and the port of its `lend`. Its `base/lent.pem` has to stand in `base` here too, and --token and --login then name files that lead nowhere. Codex plays no such round.

Once a run of furb is judged, its agent is asked in the same session what of furb held it up. Its answer stands in after.txt of the run, `why` prints it, and no number of the run counts it.

The tasks are features of real repositories from DeepSWE, each with hidden tests. A harness gets a home, a TMPDIR and a clone of its own under /tmp.

To play it yourself you need a Mac with git, uv, npm and go, an installed furb, the programs `claude` and `pi`, and a file with what `claude setup-token` gives you. All that is fetched stands in BENCH_STORE,
a folder in your home, which is ~/.cache/furb-bench/native.noindex when nothing names it:
  bench.py prepare furb,claude,pi && bench.py smoke furb,claude,pi --token <file> && bench.py play 1 furb,claude,pi --label mine --token <file>
"""
import base64, collections, concurrent.futures, contextlib, datetime, fcntl, functools, gzip, hashlib, http.client, http.server, importlib, itertools, json, math, os, pathlib, re, select, shutil, signal, socket, sqlite3, ssl, statistics, subprocess, sys, threading, time, tomllib, types, urllib.request
from compression import zstd

HOME = pathlib.Path.home()
STORE = pathlib.Path(os.environ.get("BENCH_STORE", HOME / ".cache/furb-bench/native.noindex")).resolve()  # its real path, since `walls` compares those. With this end Spotlight passes over it, whose reader took a core of 14 while a round ran
BASE, SPECS, ROOMS = STORE / "base", pathlib.Path(os.environ.get("BENCH_TASKS", STORE.parent / "deepswe/tasks")), pathlib.Path("/private/tmp/bench")
APPS, RUNS, CALLS = STORE / "apps", pathlib.Path(__file__).resolve().with_name("runs.jsonl"), STORE.parent / "calls.jsonl"
BOUND, LONGEST, SMOKED = float(os.environ.get("BENCH_BOUND", "10")), 1800, 180  # dollars, and the seconds of a task and of a smoke
TASKS = {  # the first ten of DeepSWE, in the order of the SHA-256 of their names, that a Mac plays with git, uv, npm, pnpm and go alone and whose judge holds both ways, one for each repository
  "clack-async-autocomplete-options": "pnpm install --no-frozen-lockfile",  # missed by nearly all: a new fetch aborts the controller of the one before it, and does not only ignore its answer. Missed by furb: the resolver takes two arguments, the search and an object with the signal
  "fastapi-deprecation-response-headers": """uv venv -q --seed -p 3.13 ../fastapi-venv && UV_EXCLUDE_NEWER=2026-05-20T00:00:00Z uv pip install -q -p ../fastapi-venv/bin/python -e ".[all]" pytest pytest-timeout "pytest-xdist[psutil]" pytest-cov pytest-sugar "anyio[trio]" httpx "inline-snapshot[black]" dirty-equals orjson ujson python-multipart sqlmodel flask pyjwt "pwdlib[argon2]" a2wsgi pyyaml "strawberry-graphql<1" coverage sqlalchemy starlette==1.0.0""",  # missed by furb: a path that is not deprecated has no row in the counts, not one with 0, and the router that is nearest wins at each level
  "obsidian-linter-auto-table-of-contents": "pnpm install --ignore-scripts",  # solved by nobody: the TOC keeps `[[Obsidian]]` as it was written. The judge finds its cases by the title that a model gives the new rule, so take its share of hidden tests for nothing: `Auto TOC` counts as 0 of 41 and `Auto Table of Contents` as 37 for the same work
  "kombu-single-active-consumer-priority": """uv venv -q --seed -p 3.13 ../kombu-venv && uv pip install -q -p ../kombu-venv/bin/python -e ".[msgpack,yaml,redis,mongodb,sqs,zookeeper,sqlalchemy,pyro,consul,confluentkafka]" -r requirements/test.txt""",  # missed by furb: a consumer that takes the place of a lower one also logs an event `activated`, and a manual promotion calls `on_cancel` of the one that it demotes. By furb and pi: the status of a queue with no single consumer is `None`
  "testem-bail-on-test-failure": "npm install --include=dev --no-audit --no-fund && npm install --no-save --no-audit --no-fund node@22",  # its yargs does not load in Node 26. Missed by furb: the warning on a wrong value holds the word `invalid`
  "psd-tools-blend-range-api": """uv venv -q --seed -p 3.13 ../psd-venv && uv pip install -q -p ../psd-venv/bin/python attrs typing_extensions "Pillow>=10.3.0" numpy "pytest<9" pytest-cov scipy scikit-image setuptools""",
  "etree-xml-diff-patch": "go mod download",  # the hidden diff_test.go takes the place of the one that a model wrote. When another test file of the model used a helper of that one, the older suite no longer builds: one run passed all 52 new tests and lost the 15 older ones so
  "happy-dom-abort-pending-body-reads": "npm install --include=dev --ignore-scripts --no-audit --no-fund",  # its tests of `waitUntilComplete` end by the clock, other ones at each play of a busy machine
  "aiomonitor-task-snapshots-diff": "uv venv -q --seed -p 3.13 ../aiomonitor-venv && SETUPTOOLS_SCM_PRETEND_VERSION=0.7.1 uv pip install -q -p ../aiomonitor-venv/bin/python -e . pytest==8.3.3 pytest-asyncio==0.24.0 pytest-aiohttp==1.0.5 aioconsole==0.8.1 aiohttp==3.10.10 aiotools==1.7.0 attrs==24.2.0 setuptools",  # missed by furb and pi: `/api/snapshot/: save(POST), list(GET)` means the paths /api/snapshot/save and /api/snapshot/list, and not two methods of /api/snapshot
  "task-task-graph-export": "go mod download",
  # from here the next by the same hash and rule, one for each new repository, for the pairs of furb and Pi
  "opa-template-string-reconstruction": 'go mod download',
  "mashumaro-flattened-dataclass-fields": 'uv venv -q --seed -p 3.13 ../mashumaro-venv && uv pip install -q -p ../mashumaro-venv/bin/python -e . pytest',
  "ink-grid-box-layout": 'npm install --ignore-scripts --include=dev --no-audit --no-fund && npm install --no-save --no-audit --no-fund tap-junit@5.0.4',
  "mnamer-daemon-watch-lifecycle": 'uv venv -q --seed -p 3.13 ../mnamer-venv && uv pip install -q -p ../mnamer-venv/bin/python \'appdirs>=1.4.4\' \'babelfish>=0.6.0\' \'guessit>=3.8.0\' \'requests>=2.32.0\' \'requests-cache~=0.9.8\' \'setuptools-scm>=8.0.0\' \'teletype>=1.3.4\' \'typing-extensions>=4.7.0\' \'pytest>=8.4.1\' \'pytest-cov>=6.2.1\' \'pytest-rerunfailures>=15.1\' && echo \'__version__ = "0.0.0"\' > mnamer/__version__.py',
  "cattrs-partial-structuring-recovery": 'uv venv -q --seed -p 3.13 ../cattrs-venv && uv pip install -q -p ../cattrs-venv/bin/python -e . pytest pytest-timeout pytest-benchmark hypothesis attrs',
  "returns-validated-error-accumulation": "uv venv -q --seed -p 3.13 ../returns-venv && uv pip install -q -p ../returns-venv/bin/python -e '.[check-laws]' pytest pytest-cov pytest-randomly pytest-subtests anyio",
  "pebble-durability-wait-apis": 'go mod download',
  "goreleaser-retry-publish-auditing": 'go mod download',
  "meriyah-explicit-resource-declarations": 'npm install --ignore-scripts --include=dev --no-audit --no-fund',
  "ytt-jsonpath-query-api": 'go mod download',
  "yjs-map-conflict-detection": 'npm ci --include=dev --no-audit --no-fund',
  "ts-pattern-match-each": 'npm ci --include=dev --no-audit --no-fund',
  "anko-default-function-arguments": 'go mod download',
  "kysely-window-grouping-helpers": 'pnpm install --frozen-lockfile',
  "tengo-destructuring-bindings": 'go mod download',
  "tomlkit-toml-table-converters": 'git submodule update -q --init && uv venv -q --seed -p 3.13 ../tomlkit-venv && uv pip install -q -p ../tomlkit-venv/bin/python -e . pytest pytest-cov pyyaml',
}
T95 = (12.706, 4.303, 3.182, 2.776, 2.571, 2.447, 2.365, 2.306, 2.262, 2.228, 2.201, 2.179, 2.160, 2.145, 2.131, 2.120, 2.110, 2.101, 2.093, 2.086, 2.080, 2.074, 2.069, 2.064, 2.060, 2.056, 2.052)  # of Student, for two tasks up to 28
MAKER = ("api.anthropic.com",)  # the hosts to which a model on a subscription may speak
MODELS = {"haiku": ("claude-haiku-5-5", "medium"), "sonnet": ("claude-sonnet-5-6", "medium"), "opus": ("claude-opus-5-6", "medium"), "astra": ("gpt-6.3-astra", "medium"), "sol": ("gpt-6.2-sol", "medium"), "luna": ("gpt-6-luna", "medium"), "known": ("known", "none")}
CLAUDE, CHATGPT = {"haiku", "sonnet", "opus"}, {"astra", "sol", "luna"}  # the models on a subscription of Claude, weak to strong, and on one of ChatGPT
KEEPS = CLAUDE | {"known"}  # whose tokens stand in what a harness keeps, and not in the meter
ROOMY = {"astra": (272000, 128000), "sol": (500000, 128000), "luna": (272000, 128000)}  # what a model behind the meter reads, and its longest reply
CANNOT = {  # who plays no round on a model, and why
  **dict.fromkeys(CLAUDE, {"codex": "it asks no model of Claude"}), **dict.fromkeys(CHATGPT, {"claude": "it asks no model but those of Claude"}),
  "known": dict.fromkeys(("claude", "pi", "codex"), "it is no model, and only furb can play a script in the place of one"),
}
LIST = {"haiku": (0.125, 0.01, 0.5), "sonnet": (2.5, 0.1, 10), "opus": (5, 0.2, 20), "astra": (10, 0.4, 40), "sol": (2.5, 0.1, 10), "luna": (0.125, 0.01, 0.5), "known": (0, 0, 0)}  # dollars for a million tokens: new, from the cache, written. What is new to Claude is written to its cache
LARGE = {"haiku": (100_000, (0.625, 0.05, 2.5)), "astra": (272_000, (20, 0.8, 60)), "sol": (272_000, (5, 0.2, 15)), "luna": (272_000, (0.25, 0.02, 0.75))}  # above so many tokens in one request, it costs this
DEEPSWE = "git clone -q https://github.com/datacurve-ai/deep-swe.git {0} && git -C {0} checkout -q 0b9fabb"
INSTALL = {  # what no Mac has yet, into its own folder of APPS, as its makers give it: for furb and pi what lets them ask Claude on a subscription
  "furb": "git clone -q https://github.com/uael/furb-claude-cli furb && git -C furb checkout -q 9fd6e05",
  "pi": "git clone -q https://github.com/uael/pi-claude-session pi && git -C pi checkout -q f91be84",
  "codex": "mkdir codex && cd codex && npm init -y > /dev/null && npm install --no-audit --no-fund @openai/codex@0.180.0",
}
SMOKE = "Put the word done into the file done.txt, make a new branch and commit it there."
DONE = "diff --git a/done.txt b/done.txt\nnew file mode 100644\n--- /dev/null\n+++ b/done.txt\n@@ -0,0 +1 @@\n+done\n"
KNOWN = r'''import pathlib
def reply(ask):
  name, text = [part for part in ask["history"] if part[0][:1] == "@"][-1]
  yield f"answer('nothing', {name.split()[0]!r})\n" if "played to judge furb" in text else f"""done = await bash("git checkout -qb known; git apply --index {pathlib.Path(__file__).with_name('known.patch')} && git commit -qm 'The known solution'")
answer("It is committed", {name.split()[0]!r})
"""
'''  # what stands in the place of a model
ASKS = 'printf %s "$1" | "$0" ask main -'  # by stdin, since a task can begin with a dash
AFTER = """The work above is over. {}
It was played to judge furb, the program that you work in, and not you. So this question is about furb alone: its instructions, its functions, its errors and what it told you in your turns.
Look through what you read and did above. What held you up, what did you find late or not at all, and where did a text of furb lead you to a wrong or needless step?
For each, quote the words or the call, and name the one change of furb that would have spared it. Three at most, the heaviest first. Change no file. Answer "nothing" when nothing did."""
AGAIN, FEW = "\n===== played again =====\n", 8  # what stands between two plays of a judge, and how many failed tests can be the work of a busy machine
ONE, LIVE = threading.Lock(), []  # LIVE is each run that this program holds


FIREFOX = pathlib.Path("/Applications/Firefox.app")
HIDDEN = f'(deny file-read* (subpath "{FIREFOX}"))'  # the tests of testem begin each browser that they find, and this one hangs in a wall until their 30 s end. So neither a harness nor a judge finds it, where it is installed


def sh(*words, **more): return subprocess.run([str(word) for word in words], capture_output=True, text=True, **more)


def ended(room):
  """Ends each process that stands in a room or whose words name a path there, such as a server that a harness left. One that ends can have started another a moment before, so it looks again."""
  if not room.is_relative_to(ROOMS): raise RuntimeError(f"{room} is no room of the bench")
  for _ in range(10):
    stands = {int(pid) for pid, at in re.findall(r"^p(\d+)\n(?:f.*\n)?n(.*)$", sh("lsof", "-w", "-a", "-d", "cwd", "-Fpn").stdout, re.M) if pathlib.Path(at).is_relative_to(room)}
    named = {int(pid) for pid, words in re.findall(r"^ *(\d+) (.*)$", sh("ps", "-axo", "pid=,command=").stdout, re.M) if re.search(rf"{re.escape(str(room))}(/|\s|$)", words)}
    serves = {int(pid) for pid in sh("lsof", "-t", room / "home/furb/socket").stdout.split()}  # a daemon of furb stands in no folder of its room and names none
    if not (left := (stands | named | serves) - {os.getpid()}): return
    for pid in left:
      with contextlib.suppress(ProcessLookupError, PermissionError): os.kill(pid, signal.SIGKILL)
    time.sleep(0.2)


def near(task, home, tmp, app=None):
  """The environment of a task: the same for each harness and for the judge. What a task needs, such as the pnpm that it names, stands in `base` with its version. pnpm 12 first installs again
  when somebody says `pnpm test`, and with no network it stands there for ever: `pnpm_config_verify_deps_before_run` turns that off."""
  venv = BASE / (task.split("-")[0] + "-venv")
  paths = [venv / "bin"] * venv.exists() + [f"{app}/node_modules/.bin"] * (app is not None and (app / "node_modules/node").exists()) + [BASE / "bin", BASE / "go/bin", BASE / "npm/bin", "/opt/homebrew/bin", HOME / ".local/bin", "/usr/bin", "/bin", "/usr/sbin", "/sbin"]
  return {**({"PYTHONPATH": f"{app}/src:{app}"} if app and venv.exists() else {}), "PATH": ":".join(map(str, paths)), "HOME": str(home), "TMPDIR": str(tmp), "LANG": "en_US.UTF-8", "USER": os.environ["USER"], "LOGNAME": os.environ["USER"], "SHELL": "/bin/bash",
    "GOPATH": str(BASE / "go"), "GOCACHE": str(app.parent / "gocache" if app else BASE / "gocache"), "GOFLAGS": "-modcacherw", "COREPACK_HOME": str(BASE / "corepack"), "pnpm_config_verify_deps_before_run": "false", **dict.fromkeys(("VITEST_MAX_WORKERS", "VITEST_MAX_FORKS", "VITEST_MAX_THREADS", "PYTEST_XDIST_AUTO_NUM_WORKERS"), "2"), "GOMAXPROCS": "4", "npm_config_update_notifier": "false", "GIT_AUTHOR_NAME": "dev", "GIT_AUTHOR_EMAIL": "dev@example.com", "GIT_COMMITTER_NAME": "dev", "GIT_COMMITTER_EMAIL": "dev@example.com",
    **({"CI": "1"} if task == "pebble-durability-wait-apis" else {})}  # three of its tests build blocks of over 4 GB, and skip themselves by this word: one play of all held 19 GB


def clone(task, to):
  to.parent.mkdir(parents=True, exist_ok=True)
  sh("cp", "-cR", BASE / task, to, check=True)
  if (to / "go.mod").exists(): cached(to.parent)


def cached(room):
  """The cache of Go for one room, begun as `prepare` left it and gone with the room. Go keys what it builds by the folder too and bounds no size, so one cache for all rooms grew to 38 GB in two days."""
  sh("cp", "-cR", BASE / "gocache", room / "gocache", check=True)


# The judge

def played(task, patch, at):
  """What the hidden tests say of a patch at one play, by the judge of the task itself, whose paths alone are moved. It plays code that a model wrote, so it stands behind the walls of a run. When known cases are missing, compare the versions of the test tools first:
  pytest 9 names a case of bytes in another way than pytest 8, which lost 192 of 979 cases of one task."""
  shutil.rmtree(at, ignore_errors=True); clone(task, at / "app")
  for part in ("home", "tmp", "logs/verifier", "logs/artifacts"): (at / part).mkdir(parents=True)
  shutil.copytree(SPECS / task / "tests", at / "tests")
  for path in (at / "tests").iterdir():
    text = path.read_text(errors="surrogateescape")
    if path.name in ("test.sh", "test.patch", "config.json"):
      text = re.sub(r"(?<![\w.}/])/(app|logs|tests)(?=[/\s\"';:)]|$)", rf"{at}/\1", text, flags=re.M); text = re.sub(r"/opt/(jest-)?ctrf\b", str(BASE / f"ctrf-{task}"), text)
    path.write_text(text, errors="surrogateescape")
  (at / "logs/artifacts/model.patch").write_bytes(patch)
  env = near(task, at / "home", at / "tmp", at / "app") | {"APP_DIR": str(at / "app"), "TESTS_DIR": str(at / "tests"), "VERIFIER_DIR": str(at / "logs/verifier"), "ARTIFACTS_DIR": str(at / "logs/artifacts"),
    "PYTEST_TIMEOUT": "200"}  # over the 20 s of a repository: at a load of 200 its untouched tests ran into them too, and so did two patches that passed each test that was hidden
  try: said = subprocess.run(["sandbox-exec", "-p", walls(types.SimpleNamespace(room=at, harness="judge")), "bash", str(at / "tests/test.sh")], cwd=at / "app", env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=3600).stdout
  except subprocess.TimeoutExpired as slow: said = (slow.stdout or b"") + b"\nthe judge took more than 3600 s"
  (at / "said.txt").write_bytes(said)
  got = at / "logs/verifier/reward.json"
  if not got.exists(): raise RuntimeError(f"the judge of {task} gave no verdict: {said[-600:].decode(errors='replace')}")
  return json.loads(got.read_text())


def lost(said):
  """The tests that failed at each play of a judge. None when its words name fewer than it counted, as when a patch does not apply."""
  plays = [({*re.findall(r"✗ \[([fp]2p)\] (.*)", part)}, sum(map(int, re.findall(r"[FP]2P \d+/\d+ pass (\d+) fail", part)))) for part in said.split(AGAIN)]
  return set.intersection(*[names for names, count in plays if len(names) == count]) if len(plays[0][0]) == plays[0][1] else None


def settled(got, said):
  """A verdict with the tests that failed at each play, once there was more than one."""
  if AGAIN not in said or (gone := lost(said)) is None: return got
  return got | {f"{kind}_passed": got[f"{kind}_total"] - sum(one == kind for one, _ in gone) for kind in ("f2p", "p2p")} | {"reward": int(not gone), "plays": said.count(AGAIN) + 1}


def judge(task, patch, at):
  """The verdict on a patch. One that fails a few tests is played up to three times, and a test counts as failed when it failed each time: at a load of 200 a run that had held failed two to four of
  165 tests at each play, other ones each time, and so did the known solution."""
  got = played(task, patch, at); said = (at / "said.txt").read_text(errors="replace")
  if 0 < len(lost(said) or ()) <= FEW:
    while lost(said) and said.count(AGAIN) < 2: played(task, patch, at); said += AGAIN + (at / "said.txt").read_text(errors="replace")
    (at / "said.txt").write_text(said)
  return settled(got, said)


def prepare(harnesses=""):
  def ready(task):
    app, meta = BASE / task, tomllib.loads((SPECS / task / "task.toml").read_text())["metadata"]
    if not (app / ".git/ready").exists():
      done = sh("bash", "-ec", f"""rm -rf {app}; mkdir -p {app}; cd {app}
git init -q -b main; git fetch -q --depth 1 {meta["repository_url"]} {meta["base_commit_hash"]}; git checkout -q -B main FETCH_HEAD; rm -f .git/FETCH_HEAD
git config core.hooksPath /dev/null; {TASKS[task]}; git ls-files -o --exclude-standard >> .git/info/exclude; git checkout -q -- .; touch .git/ready""", env=near(task, HOME, "/tmp"))
      if done.returncode: raise RuntimeError(f"{task}: {(done.stderr + done.stdout)[-800:]}")  # pnpm tells its faults on stdout
    if (app / "go.mod").exists(): sh("go", "test", "-run", "^$", "./...", cwd=app, env=near(task, HOME, "/tmp"))  # so no first run pays for what all rooms share
    ctrf = BASE / f"ctrf-{task}"
    if "/opt/" in (image := (SPECS / task / "environment/Dockerfile").read_text()) and not (ctrf / "node_modules").exists():
      ctrf.mkdir(parents=True, exist_ok=True); sh("npm", "install", "--no-audit", "--no-fund", *dict.fromkeys(re.findall(r"\b(?:jest|mocha)-[\w-]+@[\d.]+", image)), cwd=ctrf, check=True)
    right = judge(task, (SPECS / task / "solution/solution.patch").read_bytes(), ROOMS / "judge" / f"{task}-right")
    wrong = judge(task, b"", ROOMS / "judge" / f"{task}-wrong")
    return task, right, wrong
  BASE.mkdir(parents=True, exist_ok=True)
  if not SPECS.exists(): sh("bash", "-ec", DEEPSWE.format(SPECS.parent), check=True)
  for tool in ("github.com/ctrf-io/go-ctrf-json-reporter/cmd/go-ctrf-json-reporter@v0.1.0", "golang.org/x/tools/cmd/goyacc@v0.42.0"):
    if not (BASE / "go/bin" / tool.split("@")[0].split("/")[-1]).exists(): sh("go", "install", tool, env=near("", HOME, "/tmp"), check=True)
  APPS.mkdir(parents=True, exist_ok=True)
  for name, words in INSTALL.items():
    if name in (harnesses or name).split(",") and not (APPS / name).exists(): sh("bash", "-ec", words, cwd=APPS, check=True)
  for tool in ("rg", "fd"):  # Pi fetches these two for itself at its first start, which no room can, so each harness has the same ones
    if not (BASE / "bin" / tool).exists(): (BASE / "bin").mkdir(exist_ok=True); shutil.copy(HOME / ".pi/agent/bin" / tool, BASE / "bin" / tool)
  for tool in ("junit-to-ctrf@0.0.14", "corepack@0.34.7"):  # corepack holds the pnpm that a task names, for a room with no network
    if not (BASE / "npm/bin" / tool.split("@")[0]).exists(): sh("npm", "install", "-g", "--prefix", BASE / "npm", tool, check=True)
  with concurrent.futures.ThreadPoolExecutor(3) as side: found = [*side.map(ready, asked())]
  for task, right, wrong in found:
    fits = right["reward"] == 1 and wrong["reward"] == 0
    for one in ("right", "wrong") if fits else (): shutil.rmtree(ROOMS / "judge" / f"{task}-{one}", ignore_errors=True)
    print("holds" if fits else "BROKEN", task, "solution", [right[k] for k in ("f2p_passed", "f2p_total", "p2p_passed", "p2p_total")], "no change", [wrong[k] for k in ("f2p_passed", "f2p_total", "p2p_passed", "p2p_total")])
  sys.exit(any(right["reward"] != 1 or wrong["reward"] for _, right, wrong in found))


# The meter

class Left(Exception): """The harness took no more of its answer."""


@contextlib.contextmanager
def theirs():
  """A write to a harness. The same fault in what the host sends is no harness that left, but an answer that was cut."""
  try: yield
  except (BrokenPipeError, ConnectionResetError) as fault: raise Left from fault


class Meter(http.server.BaseHTTPRequestHandler):
  """Stands between each harness and ChatGPT. It holds the login, asks the same model at the same effort for each harness and counts what each call used.
  That server names no type of what it sends, and Pi packs what it asks as zstd: so each answer goes on as `text/event-stream`, and what comes is unpacked."""
  protocol_version, flying, ended, past = "HTTP/1.1", 0, set(), collections.defaultdict(list)

  def log_message(self, *_): pass

  def plain(self, status, value):
    text = json.dumps(value).encode()
    self.send_response(status); self.send_header("Content-Type", "application/json"); self.send_header("Content-Length", str(len(text))); self.end_headers(); self.wfile.write(text)

  def do_GET(self):
    _, run, *rest = self.path.split("?")[0].strip("/").split("/")
    if rest[-2:] != ["codex", "models"]: return self.plain(404, {"error": {"message": f"no {'/'.join(rest)} here", "code": 404}})
    self.plain(200, {"models": [one for one in catalog() if one["slug"] == MODELS[given["model"]][0]] if run.startswith("codex-") else [listing()]})

  def do_POST(self):
    raw = self.rfile.read(int(self.headers.get("Content-Length") or 0))
    _, run, *rest = self.path.split("?")[0].strip("/").split("/"); rest = "/".join(rest)
    row = {"trial": run, "t": round(time.time(), 2), "path": rest}
    if run in Meter.ended: return self.plain(410, {"error": {"message": "this run has ended", "code": 410}})
    if rest not in ("codex/responses", "backend-api/codex/responses"): note(CALLS, {**row, "status": 404}); return self.plain(404, {"error": {"message": f"no {rest} here", "code": 404}})
    with ONE:
      if spent() + Meter.flying * 0.05 >= BOUND: return self.plain(402, {"error": {"message": "the bound of dollars of the bench is reached", "code": 402}})
      Meter.flying += 1
    try:
      try: body = json.loads({"zstd": zstd.decompress, "gzip": gzip.decompress}.get(self.headers.get("Content-Encoding"), bytes)(raw))
      except Exception as fault: note(CALLS, {**row, "status": 400, "error": f"unread: {type(fault).__name__}: {fault}"[:400]}); return self.plain(400, {"error": {"message": f"the meter cannot read this request: {fault}", "code": 400}})
      self.ask(body, row)
    finally:
      with ONE: Meter.flying -= 1

  def ask(self, body, row):
    kept = STORE / "bodies" / row["trial"]; kept.mkdir(parents=True, exist_ok=True)
    for name in ["first"] * (not (kept / "first.json.gz").exists()) + ["last"]: (kept / f"{name}.json.gz").write_bytes(gzip.compress(json.dumps(body).encode(), 3))
    name, effort = MODELS[given["model"]]
    items, wrote = body.get("input") or [], []
    row["asked"] = {"items": len(items), "tools": len(body.get("tools") or []), "effort": body.get("reasoning")}
    body, heads = asked_by_codex(body, self.headers, name, effort) if row["trial"].startswith("codex-") else from_others(body, row["trial"], name, effort)
    began, used, sent, head, closed = time.time(), {}, False, None, False
    up = http.client.HTTPSConnection("chatgpt.com", timeout=600)
    try:
      if given["lent"]: up.sock = trusted("chatgpt.com"); up.sock.settimeout(600)
      up.request("POST", "/backend-api/codex/responses", json.dumps(body), {**heads, "Content-Type": "application/json"})
      answer = up.getresponse(); row["status"] = answer.status
      if answer.status != 200:
        data = answer.read(); row["error"] = data[:400].decode(errors="replace")
        self.send_response(answer.status); self.send_header("Content-Type", answer.getheader("Content-Type") or "application/json"); self.send_header("Content-Length", str(len(data)))
        for one in ("Retry-After", "X-RateLimit-Reset"):
          if answer.getheader(one): self.send_header(one, answer.getheader(one))
        self.end_headers(); sent = True; self.wfile.write(data)
      else:
        self.send_response(200); self.send_header("Content-Type", "text/event-stream"); self.send_header("Connection", "close"); sent = self.close_connection = True
        with theirs(): self.end_headers()
        for line in answer:
          if line.startswith(b"data:") and line[5:].strip() not in (b"", b"[DONE]"):
            event = json.loads(line[5:]); head = head or time.time()
            if (last := event.get("response") or {}).get("id"): row["id"], used = last["id"], last.get("usage") or used
            closed = closed or event.get("type") in ("response.completed", "response.failed", "response.incomplete")
            if event.get("type") in ("response.failed", "response.incomplete"): row["error"] = json.dumps(last.get("error") or last.get("incomplete_details"))[:400]
            if event.get("error"): row["error"] = json.dumps(event["error"])[:400]
            if (kind := event.get("type") or "").endswith(".delta") and "reasoning" not in kind: wrote.append(event.get("delta") or "")
          with theirs(): self.wfile.write(line)
        if not closed: row.setdefault("error", "the answer was cut before its end")
    except Left: row["left"] = True
    except Exception as fault:
      row["error"] = f"{type(fault).__name__}: {fault}"[:400]; row.setdefault("status", 599)
      if not sent: self.plain(502, {"error": {"message": f"chatgpt.com does not answer: {fault}", "code": 502}})
    finally: up.close()
    took, whole, out = time.time() - began, used.get("input_tokens") or 0, used.get("output_tokens") or 0; read = (used.get("input_tokens_details") or {}).get("cached_tokens") or 0
    if not whole and row.get("status") == 200 and (row.get("left") or not closed): whole, read, out, row["derived"] = *derived(body, Meter.past[row["trial"]]), size("".join(wrote)), True
    note(CALLS, {**row, "s": round(took, 2), "first_s": head and round(head - began, 2), "input": whole, "cached": read, "output": out, "thought": (used.get("output_tokens_details") or {}).get("reasoning_tokens"), "usd": price(given["model"], whole, read, out)})
    if whole: Meter.past[row["trial"]].append((body.get("input") or [], whole, (used.get("output_tokens_details") or {}).get("reasoning_tokens") or 0))


def read_of(item):
  """Each text of a part of a request that a model reads."""
  if isinstance(item, str): return [item]
  return [text for key, value in (item.items() if isinstance(item, dict) else enumerate(item) if isinstance(item, list) else ()) if key not in ("type", "role", "id", "encrypted_content", "phase", "status", "call_id", "image_url") for text in read_of(value)]
def derived(body, past):
  """What a call read, and what of it came from the cache, when no count came back since its harness left: what the call before it in the same session had read and thought, and what was added since. On 398 known calls of furb and Pi the cache was off by 70 tokens at most and the input by 78, but for 300 too few behind a call that was cut itself, whose thoughts nobody counts. An agent that a session began has calls of its own between, so the one before is the one that shares most of its beginning."""
  items = body.get("input") or []; weigh = lambda some: sum(4 + sum(map(size, read_of(one))) for one in some)
  shares = lambda other: next((n for n, (one, its) in enumerate(zip(items, other)) if one != its), min(len(items), len(other)))
  if not past: return weigh(items) + size(body.get("instructions")) + size(body.get("tools")), 0
  before, whole, thought = max(reversed(past), key=lambda one: shares(one[0])); n = shares(before)
  kept = whole - weigh(before[n:]); return max(0, kept + (thought if n == len(before) else 0) + weigh(items[n:])), max(0, kept - 11)


@functools.cache
def kit():
  """How furb asks ChatGPT, from the tree that --root names, as it stands when a round begins: it was read anew at each call, and a line that somebody was writing there dropped four calls of a round."""
  sys.path.insert(0, str(pathlib.Path(given["root"], "kits/providers"))); return importlib.import_module("chatgpt")
def signed(): return kit().heads(kit().credential(types.SimpleNamespace(name="bench", of="codex", given={"login": {"file": str(pathlib.Path(given["login"]).expanduser())}})))


def reach(host):
  """A socket to the host of a model, or with --lent to the machine that holds the logins and answers in its name."""
  return carried(*given["lent"].split(":")) if given["lent"] else socket.create_connection((host, 443), timeout=60)
def carried(machine, port):
  """The way of furb between two machines of one person. Nothing listens here, or a room would reach the lender past the door and the meter."""
  ours, its = socket.socketpair(); ours.settimeout(60)
  with its: subprocess.Popen([HOME / ".local/bin/furb", "carries", machine, f"port {port}"], stdin=its, stdout=its)
  return ours
def trusted(host):
  """The same, once who answers there has shown that it is the lender."""
  return ssl.create_default_context(cafile=BASE / "lent.pem").wrap_socket(reach(host), server_hostname=host)
def outside(host): return http.client.HTTPSConnection(host, timeout=600)


class Lender(http.server.BaseHTTPRequestHandler):
  """Answers a bench of another machine in the name of the host of a model: it puts the login of this machine in the place of the one that leads nowhere, and changes nothing else of what goes either way."""
  protocol_version = "HTTP/1.1"

  def log_message(self, *_): pass

  def do_POST(self):
    self.close_connection, host, sent = True, self.headers.get("Host", "").partition(":")[0], False
    raw = self.rfile.read(int(self.headers.get("Content-Length") or 0)); began = time.time()
    if host not in (*MAKER, "chatgpt.com"): return self.send_error(403, "no model answers there")
    if host in MAKER: own = {"authorization": "Bearer " + pathlib.Path(given["token"]).expanduser().read_text().strip()}
    else:
      with ONE: own = {key.lower(): value for key, value in signed().items() if key.lower() in ("authorization", "chatgpt-account-id")}
    up = outside(host)
    try:
      up.request(self.command, self.path, raw or None, {**{key.lower(): value for key, value in self.headers.items() if key.lower() not in ("connection", "proxy-connection", "x-api-key")}, **own}); answer = up.getresponse()
      self.send_response_only(answer.status)
      for key, value in answer.getheaders():
        if key.lower() not in ("connection", "keep-alive"): self.send_header(key, value)
      self.send_header("Connection", "close"); self.end_headers(); sent = True
      while data := answer.read1(65536): self.wfile.write(b"%x\r\n%b\r\n" % (len(data), data) if answer.chunked else data)
      if answer.chunked and self.command != "HEAD": self.wfile.write(b"0\r\n\r\n")  # only behind a whole answer, so that one which was cut reads as cut
      print(json.dumps({"t": round(began, 2), "host": host, "path": self.path, "status": answer.status, "s": round(time.time() - began, 2)}), flush=True)
    except Exception as fault:
      print(json.dumps({"t": round(began, 2), "host": host, "path": self.path, "error": f"{type(fault).__name__}: {fault}"[:300]}), flush=True)
      if not sent: self.send_error(502, "the host does not answer")
    finally: up.close()
  do_GET = do_HEAD = do_POST


def lender(port):
  """Its server, which hears this machine alone, and another one by `carried`. Its key stays beside the store, where no room reads it, and `base/lent.pem` is what the other machine trusts."""
  key, pem = STORE / "lent.key", BASE / "lent.pem"
  if not key.exists() or not pem.exists():
    os.close(os.open(key, os.O_CREAT | os.O_WRONLY, 0o600)); sh("/usr/bin/openssl", "req", "-x509", "-newkey", "rsa:2048", "-nodes", "-days", "30", "-subj", "/CN=furb-bench", "-addext", "subjectAltName=" + ",".join(f"DNS:{host}" for host in (*MAKER, "chatgpt.com")), "-keyout", key, "-out", pem, check=True)
  context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER); context.load_cert_chain(pem, key)
  server = http.server.ThreadingHTTPServer(("127.0.0.1", int(port)), Lender); server.socket = context.wrap_socket(server.socket, server_side=True, do_handshake_on_connect=False); server.handle_error = lambda *_: None; return server  # who only looks whether it is there leaves at once
def lend(port): kit(); server = lender(port); print(f"lends at port {port}", flush=True); server.serve_forever()


@functools.cache
def catalog():
  """The models as the server of ChatGPT lists them. Codex takes from there what it tells a model and which tools it gives it, so a line of our own would play another Codex."""
  with ONE: heads = signed()
  with urllib.request.urlopen(urllib.request.Request("https://chatgpt.com/backend-api/codex/models?client_version=" + sh(*VERSION["codex"]).stdout.split()[-1], headers=heads), timeout=60) as said: return json.load(said)["models"]


def asked_by_codex(body, heads, name, effort):
  """What Codex asks, as it stands: this server is its own, so only the model, the effort and the search of the web are ours. Its words beside the request go along, but for its login."""
  with ONE: own = signed()
  tools = [one for one in body.get("tools") or [] if "web_search" not in one.get("type", "")]
  asks = {**body, **({"tools": tools} if "tools" in body else {}), "model": name, "reasoning": {**(body.get("reasoning") or {}), "effort": effort}}; asks.pop("service_tier", None)
  beside = {key: value for key, value in heads.items() if key.lower().startswith(("x-codex", "x-openai", "openai-", "session", "thread", "originator", "user-agent", "version", "x-client", "accept")) and key.lower() != "accept-encoding"}
  return asks, {**beside, **{key: value for key, value in own.items() if key.lower() in ("authorization", "chatgpt-account-id")}}


def from_others(body, run, name, effort):
  """What a harness asks of a model of ChatGPT, as the server of its subscription takes it: with the login that --login names, no web search, and nothing kept there. No harness sees the login."""
  said = body["input"] if isinstance(body["input"], list) else [{"role": "user", "content": [{"type": "input_text", "text": body["input"]}]}]
  said = [{key: value for key, value in {**item, **({"role": "developer"} if item.get("role") == "system" else {})}.items() if key != "id"} for item in said if item.get("type") != "item_reference" and (item.get("type") != "reasoning" or item.get("encrypted_content"))]
  asks = {key: body[key] for key in ("instructions", "tools", "tool_choice", "parallel_tool_calls", "text", "prompt_cache_key") if body.get(key) is not None}
  if "tools" in asks: asks["tools"] = [one for one in asks["tools"] if one["type"] in ("function", "custom", "namespace", "local_shell", "tool_search")]
  asks = {"instructions": "Do the task.", "prompt_cache_key": run, **asks, "model": name, "input": said, "store": False, "stream": True, "include": ["reasoning.encrypted_content"], "reasoning": {"effort": effort, "summary": "auto"}}
  with ONE: heads = signed()
  return asks, {**heads, "session-id": asks["prompt_cache_key"], "openai-beta": "responses=experimental", "Accept": "text/event-stream"}


def listing():
  """The model as the list of a subscription of ChatGPT names it."""
  name, most = MODELS[given["model"]][0], ROOMY[given["model"]][0]
  return {"slug": name, "visibility": "list", "display_name": name, "context_window": most, "max_context_window": most, "supported_in_api": True, "supported_reasoning_levels": [{"effort": one, "description": one} for one in ("low", "medium", "high")], "default_reasoning_level": "medium", "input_modalities": ["text", "image"]}
def seeming():
  """A login of ChatGPT that leads nowhere, for a harness that wants one: the meter holds the real one."""
  part = lambda value: base64.urlsafe_b64encode(json.dumps(value).encode()).decode().rstrip("=")
  return ".".join([part({"alg": "none"}), part({"exp": 4102444800, "https://api.openai.com/auth": {"chatgpt_account_id": "bench", "chatgpt_plan_type": "plus"}}), "bench"])


class Door(http.server.BaseHTTPRequestHandler):
  """The one way out of a room whose model is on a subscription. It leads to the hosts of its maker and refuses each other, so no published solution comes in."""
  protocol_version = "HTTP/1.1"

  def log_message(self, *_): pass

  def do_CONNECT(self):
    host, run = self.path.rpartition(":")[0], base64.b64decode((self.headers.get("Proxy-Authorization") or " ").split(" ")[1]).decode().partition(":")[0]
    row = {"trial": run, "t": round(time.time(), 2), "host": host}
    if host not in MAKER: note(STORE / "door.jsonl", {**row, "open": False}); return self.send_error(403, "this room is closed")
    try: up = reach(host)
    except OSError as fault: note(STORE / "door.jsonl", {**row, "error": f"{type(fault).__name__}: {fault}"}); return self.send_error(502, "the host does not answer")
    note(STORE / "door.jsonl", {**row, "open": True})
    with up:
      self.send_response(200, "Connection established"); self.end_headers(); self.close_connection = True
      other = {self.connection: up, up: self.connection}
      while ready := select.select([*other], [], [], LONGEST)[0]:
        for one in ready:
          try: data = one.recv(65536); other[one].sendall(data)
          except OSError: return
          if not data: return


def rate(model, whole): return LARGE[model][1] if model in LARGE and whole > LARGE[model][0] else LIST[model]

def price(model, whole, read, out): new, kept, wrote = rate(model, whole); return round(((whole - read) * new + read * kept + out * wrote) / 1e6, 7)


def lines(path): return [json.loads(line) for line in open(path)] if path.exists() else []
def spent():
  """The dollars of the bench on this machine since it began, by the list of prices: each call through the meter, and each run on Claude. A run of somebody else, whose line stands in runs.jsonl too, left no folder here."""
  return sum(row.get("usd") or 0 for row in lines(CALLS)) + sum((row.get("usd") or 0) + (row.get("after_usd") or 0) for row in lines(RUNS) if row["model"] in CLAUDE and (STORE / "runs" / row["run"]).exists())
def note(path, row):
  with ONE, open(path, "a") as file: fcntl.flock(file, fcntl.LOCK_EX); file.write(json.dumps(row) + "\n")


# The harnesses. Each takes the run, and gives its command and what its environment needs beside that of the task

def put(path, value):
  path.parent.mkdir(parents=True, exist_ok=True); path.write_text(value if isinstance(value, str) else json.dumps(value, indent=1))


def claude(run):
  put(run.home / ".claude.json", {"hasCompletedOnboarding": True, "bypassPermissionsModeAccepted": True})
  return ["claude", "-p", "--model", run.name, "--effort", run.effort, "--dangerously-skip-permissions", "--", run.text], {"CLAUDE_CODE_OAUTH_TOKEN": run.token, "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC": "1", "DISABLE_AUTOUPDATER": "1"}


def pi(run):
  if run.model in CLAUDE: return ["pi", "-p", "--no-extensions", "-e", str(APPS / "pi"), "--model", f"claude-session/{run.name}", "--thinking", run.effort, "--", run.text], {"CLAUDE_CODE_OAUTH_TOKEN": run.token, "PI_SKIP_VERSION_CHECK": "1"}
  put(run.home / ".pi/agent/auth.json", {"openai-codex": {"type": "oauth", "access": seeming(), "refresh": "bench", "expires": 4102444800000, "accountId": "bench"}}); put(run.home / ".pi/agent/settings.json", {"transport": "sse"})
  put(run.home / ".pi/agent/models.json", {"providers": {"openai-codex": {"baseUrl": run.url, "models": [{"id": run.name, "reasoning": True, "input": ["text", "image"], "contextWindow": run.window, "maxTokens": run.longest}]}}})
  return ["pi", "-p", "--model", f"openai-codex/{run.name}", "--thinking", run.effort, "--", run.text], {"PI_SKIP_VERSION_CHECK": "1"}


def codex(run):
  """Its own provider with another address speaks by a socket first and names ChatGPT as its host, so the meter stands as a provider that takes the login of ChatGPT. Its sandbox cannot begin within that of `walls`."""
  put(run.home / ".codex/auth.json", {"auth_mode": "chatgpt", "OPENAI_API_KEY": None, "tokens": {"id_token": seeming(), "access_token": seeming(), "refresh_token": "bench", "account_id": "bench"}, "last_refresh": "2099-01-01T00:00:00Z"})
  put(run.home / ".codex/config.toml", f'''model = "{run.name}"
model_reasoning_effort = "{run.effort}"
model_provider = "bench"
web_search = "disabled"
check_for_update_on_startup = false
[model_providers.bench]
name = "OpenAI"
base_url = "{run.url}/codex"
wire_api = "responses"
requires_openai_auth = true
supports_websockets = false
[analytics]
enabled = false
''')
  return [str(APPS / "codex/node_modules/.bin/codex"), "exec", "--dangerously-bypass-approvals-and-sandbox", "--", run.text], {"CODEX_HOME": str(run.home / ".codex")}


def scripted():
  """The kit that puts a script in the place of a model. Each release brings it."""
  return at if (at := pathlib.Path(given["root"], "check/scripted")).exists() else sys.exit(f"known needs the folder {at}: name the tree of furb by --root")


def furb(run):
  """A session that begins with its daemon and is asked the task. A room gets what this machine has compiled already, which takes a minute else. A daemon takes the `PATH` of a login shell, in which /etc/profile puts
  the folders of the system first: so that of the task stands in the .profile of the room, or furb alone would have another Python than the others."""
  env, at, mine = {"FURB_HOME": str(run.home / "furb"), "FURB_ROOT": given["root"]}, run.home / ".cache/furb", {}
  if not at.exists():
    at.mkdir(parents=True)
    if (HOME / ".cache/furb/interpreter").exists(): (at / "interpreter").symlink_to(HOME / ".cache/furb/interpreter")
    if (HOME / ".cache/furb/made").exists(): sh("cp", "-cR", HOME / ".cache/furb/made", at / "made")
  put(run.home / ".profile", f"export PATH='{near(run.task, run.home, run.room / 'tmp', run.room / 'app')['PATH']}'\n"); model = f"{run.model}/{run.effort}"
  if run.model in CHATGPT: env["FURB_OPENAI_URL"], model, mine = run.url, f"codex/{run.name}/{run.effort}", {"of": "codex", "login": {"file": f"{run.home}/login.json"}}; put(run.home / "login.json", {"access": seeming(), "refresh": "", "expires": 4102444800000, "account": "bench"})
  elif run.model in CLAUDE: mine = {"of": "claude", "token": {"file": f"{run.room}/token"}}; put(run.room / "token", run.token)
  else: model = f"scripted/{run.room}/model.py"; put(run.room / "model.py", KNOWN); put(run.room / "known.patch", known.read_text() if (known := SPECS / run.task / "solution/solution.patch").exists() else DONE)
  line = lambda value: "{ " + ", ".join(f"{key} = {line(one)}" for key, one in value.items()) + " }" if isinstance(value, dict) else json.dumps(value)
  put(run.home / "furb/furb.toml", f"model = {line(model)}\n" + (f"[kits.providers]\naccounts = [{line({'name': 'bench', **mine})}]\n" + f"[kits.claude-cli]\non = true\nfrom = {line(str(APPS / 'furb'))}\n" * (run.model in CLAUDE) if mine else f"[kits.scripted]\non = true\nfrom = {line(str(scripted()))}\n"))
  if given["kits"]:  # these alone, and the others off
    there = {path.parent.name for path in pathlib.Path(given["root"], "kits").glob("*/kit.toml")}; names = {*given["kits"].split(",")}
    if gone := names - there - {"claude-cli", "scripted"}: sys.exit(f"--kits names {', '.join(sorted(gone))}, and this furb has {', '.join(sorted(there))}")
    put(run.home / "furb/furb.toml", (run.home / "furb/furb.toml").read_text() + "".join(f"[kits.{name}]\non = false\n" for name in sorted(there - names)))
  return ["bash", "-c", f'"$0" begin main > /dev/null && {ASKS}', given["furb"], run.text], env


HARNESSES = {one.__name__: one for one in (furb, claude, pi, codex)}
VERSION = {"claude": ["claude", "--version"], "pi": ["pi", "--version"], "codex": [APPS / "codex/node_modules/.bin/codex", "--version"]}


@functools.cache
def taken():
  """Each port of this machine on which somebody listened before this bench opened its own, with one address where he hears. `localhost` in a wall means all addresses of this machine, that of a private network too."""
  rows = [row.split()[3].rpartition(".") for row in sorted(sh("/usr/sbin/netstat", "-anlp", "tcp", check=True).stdout.splitlines(), reverse=True) if "LISTEN" in row.split()]  # so that an address of IPv4 is taken first
  return {int(port): "127.0.0.1" if at == "*" else at for at, _, port in rows}


def walls(run):
  """What a harness may reach: the meter, its room and its programs, and neither the network but the door of a subscription, nor what this bench holds, nor what else stands on the machine. No socket outside of its room is
  open, nor a port on which somebody listened before: by those of the furb of a person, each room could run what it liked outside. A port that is free stays open, since tests of the tasks listen there. The tasks are public with
  their solutions, and with an open network one harness laid the published solution over its clone and was judged as solved. With no network each one searched the whole disk
  for another copy, up to ten minutes, so the large folders are not listed and a search of all ends in seconds. They are named by
  `literal`, since programs load from below them, and a wall that refuses `/` itself ends each program at its start with signal 6. Nothing is written but in the room, the cache of Go and the folders for
  passing files: a run of furb said `corepack disable`, which took pnpm off the machine and from each judge after it."""
  under = lambda kind, *paths: " ".join(f'({kind} "{path}")' for path in paths)
  own = f'(allow file-read-data (literal "{given["furb"]}") {under("subpath", *[pathlib.Path(given["root"], part) for part in ("kits", "crates", "interpreter")], *[scripted()] * (given["model"] == "known"))})' if run.harness == "furb" else ""  # and not this folder, which says what each task catches
  return (f'(version 1)(allow default)(deny network-outbound (remote ip "*:*"))(allow network-outbound (remote ip "localhost:*"))'
    f'{"".join(f'(deny network-outbound (remote ip "localhost:{port}"))' for port in sorted(taken()))}(deny network-outbound (remote unix-socket))(allow network-outbound (remote unix-socket (subpath "{run.room}")) (remote unix-socket (literal "/private/var/run/mDNSResponder")))'
    f'(deny file-read-data {under("literal", "/private/tmp", "/private/var/run", "/Users", "/Applications", "/Library", "/System", "/System/Library")} {under("subpath", "/System/Volumes", "/Volumes", ROOMS, HOME)})(deny file-write* (subpath "/"))(allow file-write* {under("subpath", "/dev", "/private/tmp", "/private/var/folders", "/private/var/tmp")})(deny file-write* (subpath "{ROOMS}"))'
    f'(allow file-read-data {under("subpath", *[HOME / part for part in (".local", ".pi/agent/bin", ".pi/agent/install", ".cache/uv", ".cache/furb")])})'
    f'(allow file-read-data {under("subpath", run.room, *[STORE / part for part in ("base", "apps")])})(allow file-write* {under("subpath", run.room, BASE / "go")}){own}{HIDDEN}')


@functools.cache
def built():
  """The folder of the furb that plays, and a hash of what of it a model reads: three builds that differed in their texts alone once wrote one version into their rows, and only their label told them apart."""
  at = pathlib.Path(given["root"]); texts = sorted(path for part in ("crates/furb-agent/text", "kits") for path in (at / part).rglob("*") if path.is_file() and path.suffix in (".py", ".md", ".toml") and "__pycache__" not in path.parts)
  return f"{at.name} {hashlib.sha256(b''.join(str(path.relative_to(at)).encode() + b'\0' + path.read_bytes() for path in texts)).hexdigest()[:12]}"


class Run:
  def __init__(self, harness, task, model, port=0, name=""):
    with ONE:
      for number in itertools.count(1):  # another bench.py can play beside this one
        self.id = name or f"{harness}-{task.split('-')[0]}-{model[:3]}{number}"; self.kept = STORE / "runs" / self.id
        try: self.kept.mkdir(parents=True, exist_ok=bool(name)); break
        except FileExistsError: pass
    self.harness, self.task, self.model = harness, task, model; self.name, self.effort = MODELS[model]; LIVE.append(self)
    self.env = {}; self.room = ROOMS / self.id; self.home = self.room / "home"
    if not name:
      shutil.rmtree(self.room, ignore_errors=True)
      for part in ("home", "tmp"): (self.room / part).mkdir(parents=True)
    self.door = f"http://{self.id}:door@127.0.0.1:{given.get('door')}"
    self.url, self.text = f"http://127.0.0.1:{port}/t/{self.id}", SMOKE if task == "smoke" else (SPECS / task / "instruction.md").read_text().strip()
    self.window, self.longest = ROOMY.get(model, (0, 0)); self.token = pathlib.Path(given["token"]).expanduser().read_text().strip() if model in CLAUDE else ""

  def play(self):
    clone(self.task, self.room / "app"); words, more = HARNESSES[self.harness](self)
    self.env = near(self.task, self.home, self.room / "tmp", self.room / "app") | more
    if self.model in CLAUDE: self.env |= {name: self.door for name in ("HTTPS_PROXY", "HTTP_PROXY", "https_proxy", "http_proxy")} | {"NO_PROXY": "localhost,127.0.0.1"} | ({"NODE_EXTRA_CA_CERTS": str(BASE / "lent.pem")} if given["lent"] else {})
    row = {"run": self.id, "t": round(time.time()), "harness": self.harness, "task": self.task, "model": self.model, "label": given["label"], "version": given["versions"][self.harness]} | ({"build": built()} if self.harness == "furb" else {}); put(self.kept / "began.json", row); began = time.time()
    row["code"] = self.runs(words, "said.txt", SMOKED if self.task == "smoke" else LONGEST); row["s"] = round(time.time() - began, 1)
    if row["code"] in (126, 127): raise RuntimeError(f"it did not start: {(self.kept / 'said.txt').read_text(errors='replace')[-300:]}")
    return self.finish(row)

  def runs(self, words, said, most):
    """The exit code of a command in the closed room, once it ended. What it asks of the meter later is refused."""
    Meter.ended.discard(self.id)
    with open(self.kept / said, "wb") as out:
      child = subprocess.Popen(["sandbox-exec", "-p", walls(self), *words], cwd=self.room / "app", env=self.env, stdin=subprocess.DEVNULL, stdout=out, stderr=subprocess.STDOUT, start_new_session=True)
      try: code = child.wait(most)
      except subprocess.TimeoutExpired: code = "timeout"
    Meter.ended.add(self.id)
    try: os.killpg(child.pid, signal.SIGKILL)
    except (ProcessLookupError, PermissionError): pass
    return code

  def judged(self, base):
    """What the hidden tests say of what stands in the room, with its patch and the words of the judge kept."""
    patch = subprocess.run(["git", "diff", "--binary", base, "HEAD"], cwd=self.room / "app", capture_output=True).stdout; (self.kept / "model.patch").write_bytes(patch); at = ROOMS / "judge" / self.id
    got = judge(self.task, patch, at); shutil.copy(at / "said.txt", self.kept / "judge.txt"); return {k: v for k, v in got.items() if k in ("reward", "f2p_passed", "f2p_total", "p2p_passed", "p2p_total", "plays")}

  def asked_after(self, row, result):
    """What of furb held its agent up, in its own words, once its work is judged, by the question AFTER in the same session: what served it was ended with the turn before, and begins again with the words.
    The time and the tokens of the run are counted before it, its log is kept without it, and no fault of it takes the run away. The effort stays, since another one would read the whole past again at the full price."""
    if self.harness != "furb" or not self.env or not row["calls"]: return {}
    try:
      before = used(self, row["t"])["usd"]; self.runs(["bash", "-c", ASKS, given["furb"], AFTER.format(result)], "after.txt", 400); ended(self.room)
      return {"after_usd": round(used(self, row["t"])["usd"] - before, 7)}
    except Exception as fault: return {"after_fault": f"{type(fault).__name__}: {fault}"[:300]}

  def finish(self, row):
    """Counts and judges what the harness left, keeps its log and removes its room."""
    row.setdefault("s", round((self.kept / "said.txt").stat().st_mtime - row["t"], 1))
    ended(self.room)
    self.keeps("log")
    if self.task == "smoke": row |= used(self, row["t"]) | {"done": "done" in sh("git", "log", "--all", "-p", "--format=", "--", "done.txt", cwd=self.room / "app").stdout}; row |= self.asked_after(row, "It " + ("holds." if row["done"] else "does not hold.")); row["done"] and shutil.rmtree(self.room, ignore_errors=True); return row  # the room of one that failed stays, with its logs
    base = tomllib.loads((SPECS / self.task / "task.toml").read_text())["metadata"]["base_commit_hash"]
    row["open_edits"] = len(sh("git", "status", "--porcelain", cwd=self.room / "app").stdout.splitlines())
    row |= used(self, row["t"]); why = self.broken(row); row |= {"broken": why} if why else {}; note(STORE / "unjudged.jsonl", row)
    row |= self.judged(base)
    row |= self.asked_after(row, f"Hidden tests judged it: {row.get('f2p_passed')} of the {row.get('f2p_total')} for what was asked pass, and {row.get('p2p_passed')} of the {row.get('p2p_total')} for what stood before.")
    note(RUNS, row)
    for part in (self.room, ROOMS / "judge" / self.id): shutil.rmtree(part, ignore_errors=True)
    return row

  def broken(self, row):
    """What of the machine or the network ended a run, and not its model: it stands in no table and is played again."""
    if not row["calls"]: return "it asked no model: " + (self.kept / "said.txt").read_text(errors="replace")[-300:]
    ways = [way for way in lines(STORE / "door.jsonl" if self.model in KEEPS else CALLS) if way["trial"] == self.id and way["t"] > row["t"] - 1]
    if ways and (last := ways[-1]).get("error"): return f"its last call failed: {last['error']}"
    if row.get("code") == "timeout" and (lost := [way for way in ways if way.get("error") and way.get("status", 599) == 599]): return f"its time ran out, and {len(lost)} of its calls found no network: {lost[-1]['error']}"

  def logs(self):
    """The agent that was asked goes before those that it began. This disk finds the LOG of a browser under the name `log` too, and 59 of them once left a run without its verdict."""
    own = (lambda path: path.open("rb").read(6) == b"SQLite") if self.harness == "furb" else (lambda path: "/projects/" in str(path))
    return sorted((path for path in self.home.rglob("log" if self.harness == "furb" else "*.jsonl") if path.is_file() and own(path)), key=lambda path: (self.harness == "furb" and max(at for _, at, words in told(path) if words[0] == "created"), path))

  def keeps(self, name):
    """Copies each log to what is kept of the run. A daemon that was killed left its last rows beside the log, so they go into it first."""
    for n, path in enumerate(self.logs()):
      if self.harness == "furb":
        with contextlib.closing(sqlite3.connect(path)) as db: db.execute("pragma wal_checkpoint(truncate)")
      shutil.copy(path, self.kept / f"{name}{n or ''}")


def amended(run, change):
  """Changes the last line of a run by what change() gives for it. It writes all lines anew in the same file, and a round that adds its own waits for that."""
  with open(RUNS, "r+") as file:
    fcntl.flock(file, fcntl.LOCK_EX); rows = [json.loads(line) for line in file]
    mine = [row for row in rows if row["run"] == run]
    if not mine: sys.exit(f"no run is named {run}")
    mine[-1] |= change(mine[-1]); file.seek(0); file.write("".join(json.dumps(row) + "\n" for row in rows)); file.truncate()
  return mine[-1]


def rejudge(count, *runs):
  """The hidden tests again on what each run left, in turn, by the rule of judge(): a test that held at one play, the first one among them, is not lost, and the line of the run says so.
  A run whose judge gave no verdict has no line yet: it gets the one that waited, so nothing is paid twice."""
  tasks, waits = {row["run"]: row["task"] for row in lines(RUNS)}, {row["run"]: row for row in lines(STORE / "unjudged.jsonl")}
  for turn in range(int(count)):
    for run in runs:
      at, kept = ROOMS / "judge" / f"{run}-again{turn}", STORE / "runs" / run
      if run not in tasks:
        got = judge(waits[run]["task"], (kept / "model.patch").read_bytes(), at); shutil.copy(at / "said.txt", kept / "judge.txt"); shutil.rmtree(at, ignore_errors=True); tasks[run] = waits[run]["task"]
        row = waits[run] | {key: got[key] for key in ("reward", "f2p_passed", "f2p_total", "p2p_passed", "p2p_total", "plays") if key in got}; note(RUNS, row); print(json.dumps(row), flush=True); continue
      played(tasks[run], (kept / "model.patch").read_bytes(), at)
      said = (kept / "judge.txt").read_text(errors="replace") + AGAIN + (at / "said.txt").read_text(errors="replace"); (kept / "judge.txt").write_text(said); shutil.rmtree(at, ignore_errors=True)
      row = amended(run, lambda row: settled(row, said)); print(run, {key: row.get(key) for key in ("reward", "f2p_passed", "f2p_total", "p2p_passed", "p2p_total", "plays")}, *(gone := sorted(lost(said) or ()))[:5], f"and {len(gone) - 5} more" * (len(gone) > 5), flush=True)


def clock(*names):
  """When each reply of a run began and ended. What lies between two is a command, and what lies before the first is the start of the harness. As many tokens written anew at each reply are a part of
  the request that stands outside of the cache: furb paid its instructions so on gpt-6.3-astra, 7,530 tokens each time."""
  for name in names:
    kept = STORE / "runs" / name; row = json.loads((kept / "began.json").read_text()); made = []
    if row["model"] not in KEEPS: made = sorted((one["t"], one["t"] + one["s"], one.get("cached") or 0, (one.get("input") or 0) - (one.get("cached") or 0), one.get("output") or 0) for one in lines(CALLS) if one["trial"] == name and one.get("s"))
    elif row["harness"] == "furb":
      said = told(kept / "log"); began = {f"reply{n}": at for n, at, words in said if words[0] == "reply"}
      made = [(began[w[1]], at, *(w[2][2].get(k) or 0 for k in ("read", "written", "out"))) for _, at, w in said if w[0] == "done" and w[1] in began and w[2] and w[2][2]]
    else:
      seen, last = {}, row["t"]
      for path in sorted(kept.glob("log*")):
        for one in lines(path):
          said, at = one.get("message") or {}, datetime.datetime.fromisoformat(one["timestamp"]).timestamp() if one.get("timestamp") else last
          if said.get("usage") and said.get("model") != "<synthetic>": seen[said["id"]] = (seen.get(said["id"], (last,))[0], at, *(said["usage"].get(k) or 0 for k in ("cache_read_input_tokens", "cache_creation_input_tokens", "output_tokens")))
          else: last = at
      made = [*seen.values()]
    print(f"{name}, {row['label']}\n   from     to  seconds     cached    written     said")
    for began_at, ended_at, read, written, out in made: print(f"{began_at - row['t']:7.0f}{ended_at - row['t']:7.0f}{ended_at - began_at:9.0f}{read:11,}{written:11,}{out:9,}")


def finish(*names):
  for name in names:
    row = json.loads((STORE / "runs" / name / "began.json").read_text())
    print(json.dumps(Run(row["harness"], row["task"], row["model"], name=name).finish(row)), flush=True)


def opened(log):
  """A log to read alone. One that its daemon closed has no file beside it, and opens only as one that never changes."""
  return contextlib.closing(sqlite3.connect(f"file:{log}?{'mode=ro' if pathlib.Path(f'{log}-wal').exists() else 'immutable=1'}", uri=True))


def told(log):
  """The rows of a log of furb as (row, when, words). The end of a reply has its program and what it used, what a person asks is an ask, and an agent is created behind the rows that it has of the one whose copy it is."""
  with opened(log) as db:
    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); from tokens import whole  # a long text stands apart from the rows that say it
    rows = [(row, at, whole(db, said)) for row, at, said in db.execute("select row, at, said from log order by row")]
    one, code = json.loads(db.execute("select said from stands").fetchone()[0])[0], collections.defaultdict(str)
  for n, (row, at, words) in enumerate(rows):
    if words[0] == "wrote": code[words[1]] += words[2] or ""
    elif words[0] in ("reply", "write"): words.insert(1, "")
    elif words[0] == "say" and re.search(r"^@.*\.ask\d+$", words[1]): rows[n] = row, at, ["ask", *words[1:]]
    elif words[0] == "done" and words[1][:5] == "reply" and words[2]: words[2] = [code[words[1]], None, words[2]]
  first = sum(at < one["born"] for _, at, _ in rows); return [*rows[:first], (rows[first][0] if rows[first:] else 1, one["born"], ["created", one["name"]]), *rows[first:]]


def replies(log):
  """The replies of a log of furb, as their input, what of it came from the cache, what they wrote, and the dollars that furb counted, with the requests that kept its cache warm.
  Of a reply that furb stopped the provider tells no output, or the 5 tokens of its first moment, so that is a guess and has no dollars: it wrote for its seconds as fast as the others did. Where its input is missing too, its past came from the cache and what was new to it did not."""
  said = told(log); own = max(row for row, _, words in said if words[0] == "created"); began, counted, ended, cut = {}, {}, {}, set()
  for row, at, words in said:
    if words[0] == "reply": began[f"reply{row}"] = at, sum(len(text) for _, text in words[4])
    elif words[0] == "done" and words[1] in began and words[2] and words[2][2]:
      counted[words[1]], ended[words[1]] = words[2][2], at
      if words[3:] and words[3] == "it was stopped": cut.add(words[1])
    elif words[0] == "stop" and words[-1] in began and words[-1] not in counted: ended[words[-1]] = at
  whole = counted.keys() - cut; speed, past, rows = sum(counted[name]["out"] for name in whole) / max(1, sum(ended[name] - began[name][0] for name in whole)), 0, {}
  for name in began:
    wrote = round(speed * (ended[name] - began[name][0])) if name in ended else 0
    if name in counted: one = counted[name]; past = sum(one.get(k) or 0 for k in ("read", "written", "new")); rows[name] = (past, one.get("read") or 0, max(one["out"], wrote), None) if name in cut else (past, one.get("read") or 0, one["out"], one.get("usd"))
    elif name in ended: new = round(began[name][1] / 3.2); rows[name] = past + new, past, wrote, None; past += new
  return [row for name, row in rows.items() if int(name.removeprefix("reply")) >= own]  # the log of a copy holds what its source paid too


def asks(run, since=0):
  """The calls of a run in their order: what each read, what of it came from the cache, what it wrote, what it keeps for an hour, and the dollars that furb says. A run that was taken away gave its name to the next, so what came before this one began is not its own."""
  if run.model not in KEEPS:
    calls = [c for c in lines(CALLS) if c["trial"] == run.id and c.get("status") == 200 and c["t"] > since - 1]; whole = [c for c in calls if c.get("output") and not c.get("derived")]; wrote = lambda c: c["s"] - (c.get("first_s") or 0); speed, rows = sum(c["output"] for c in whole) / max(1, sum(map(wrote, whole))), []
    for c in calls: rows.append((c.get("input") or 0, c.get("cached") or 0, max(c.get("output") or 0, round(speed * wrote(c)) if c.get("derived") else 0)))  # no count tells what a reply that its harness cut still thought, so it takes the dearer one: its text, or its seconds as fast as the others wrote
  elif run.harness == "furb": rows = [(*row[:3], 0, row[3]) for log in run.logs() for row in replies(log)]
  else:
    seen = {}
    for path in run.logs():
      for line in open(path, errors="replace"):
        if '"usage"' not in line: continue
        try: one = json.loads(line); said = one.get("message") or {}
        except ValueError: continue
        if said.get("usage") and said.get("model") != "<synthetic>":
          u = said["usage"]; read = u.get("cache_read_input_tokens") or 0
          first = seen.get(said["id"], (one.get("timestamp") or "",))[0]; seen[said["id"]] = (first, (u.get("input_tokens") or 0) + (u.get("cache_creation_input_tokens") or 0) + read, read, u.get("output_tokens") or 0, (u.get("cache_creation") or {}).get("ephemeral_1h_input_tokens") or 0)
    for path in run.home.glob(".pi/agent/sessions/**/*.jsonl") if run.harness == "pi" else ():  # a summary that Pi writes of its past stands in no log of Claude, and Pi keeps what it took beside it
      for one in lines(path):
        if one.get("type") != "compaction": continue
        if not (u := one.get("usage")): raise RuntimeError(f"Pi kept no count of a summary of {one.get('tokensBefore')} tokens, so the dollars of {run.id} are not whole")
        seen[one["id"]] = (one["timestamp"], u["input"] + u["cacheRead"] + u["cacheWrite"], u["cacheRead"], u["output"], u.get("cacheWrite1h") or 0)
    rows = [row[1:] for row in sorted(seen.values(), key=lambda row: row[0])]  # an agent that one of them began has a log of its own, whose name can stand first
  return rows


def used(run, since=0):
  """The calls of a run with their tokens, at the price of the list."""
  rows = asks(run, since); whole, read, out = (sum(row[n] for row in rows) for n in range(3))
  hour = sum(row[3] * rate(run.model, row[0])[0] * 0.6e-6 for row in rows if row[3:])  # Claude Code keeps its cache for an hour: such a write costs 1.6 times that of five minutes
  usd = sum(row[4] if row[4:] and row[4] is not None else price(run.model, *row[:3]) for row in rows)
  return {"calls": len(rows), "input": whole, "cached": read, "output": out, "usd": round(usd + hour, 7), "first_input": rows[0][0] if rows else 0, "most_input": max((row[0] for row in rows), default=0)}


def served(names):
  """Opens the meter and asks each harness for its version."""
  if unknown := {*names} - {*HARNESSES}: sys.exit(f"no harness is named {sorted(unknown)}: {', '.join(HARNESSES)}")
  if "furb" in names and not os.access(given["furb"], os.X_OK): sys.exit(f"no furb stands at {given['furb']}: install it, or name one by --furb")
  if given["model"] in CLAUDE and not given["token"]: sys.exit("--token has to name a file with what `claude setup-token` gives")
  given["versions"] = {name: ((sh(*(VERSION | {"furb": [given["furb"], "--version"]})[name]).stdout or "").strip().splitlines()[-1:] or ["?"])[0].strip() for name in names}
  if given["model"] in CHATGPT: kit()
  taken()  # before its own two stand
  servers = [http.server.ThreadingHTTPServer(("127.0.0.1", 0), one) for one in (Meter, Door)]
  for server in servers: threading.Thread(target=server.serve_forever, daemon=True).start()
  given["door"] = servers[1].server_port; return servers[0].server_port


def stopped(*_):
  """Ends what stands in the rooms of its runs before this program ends. A harness has a process group of its own, so it hears of no stop: four of them went on asking their models once."""
  ONE.acquire(timeout=5)  # From here no run begins and none writes its line: each that was ended made room for the next one, so a stop in one round began and killed all eight that were left.
  subprocess.Popen([sys.executable, "-I", pathlib.Path(__file__).resolve(), "ends", *(place for run in LIVE for place in (run.room, ROOMS / "judge" / run.id))], start_new_session=True, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)  # who stops this program kills it a moment later, and six runs of a round were left alive for a day, as the look at each room takes seconds
  os._exit(143)


def ends(*rooms):
  for room in rooms: ended(pathlib.Path(room))


def dearest(names):
  """What runs of these harnesses cost at most: each as the dearest of its harness on this model until now, and one that never ran as the dearest of all, or as the most tokens of a run on any model at the price of this one."""
  every = [row for row in lines(RUNS) if row.get("usd")]; seen = [(row["harness"], row["usd"]) for row in every if row["model"] == given["model"]]
  most = max((usd for _, usd in seen), default=max((price(given["model"], row["input"], row["cached"], row["output"]) for row in every), default=1))
  return sum(max((usd for one, usd in seen if one == name), default=most) for name in names)


def torn(log):
  """Whether an agent of furb was asked with a traceback, but for that of a command of its own which ended with a code. A round of ten tasks was about to begin on a build whose every turn held one, and its smoke had said that it works."""
  return sum(words[0] == "reply" and any("Refused: $ " not in one for one in json.dumps(words).split("Traceback (most recent call last)")[1:]) for _, _, words in told(log))


def smoke(harnesses):
  names, app = harnesses.split(","), BASE / "smoke"; port = served(names)
  if not app.exists(): app.mkdir(parents=True); sh("sh", "-c", "echo A folder to try in > README.md && git init -q -b main && git add . && git -c user.name=dev -c user.email=dev@example.com commit -qm first", cwd=app, check=True)
  def one(name):
    run = Run(name, "smoke", given["model"], port)  # first what broke this machine once: a write outside of the room
    wrote = sh("sandbox-exec", "-p", walls(run), "bash", "-c", 'for at; do touch "$at/.wall" && rm "$at/.wall" && echo "$at"; done', "wall", run.room, "/opt/homebrew/bin", BASE / "npm/bin", APPS, HOME, ROOMS, cwd=run.room, env=near("smoke", run.home, run.room / "tmp"))  # with the programs that a harness gets
    if wrote.stdout.splitlines() != [str(run.room)]: print(f"FAILS {name}: its wall lets it write at {wrote.stdout.splitlines()}, and only {run.room} is its own. {wrote.stderr[-600:]}", flush=True); return False
    heard = [["-U", str(path)] for path in (HOME / ".furb/home/socket", "/private/var/run/com.docker.vmnetd.sock", *pathlib.Path("/private/var/run").glob("com.apple.launchd.*/Listeners")) if pathlib.Path(path).exists()] + [["-z", at, str(port)] for port, at in sorted(taken().items())]
    if met := [" ".join(one) for one in heard if sh("sandbox-exec", "-p", walls(run), "/usr/bin/nc", "-w", "2", *one, stdin=subprocess.DEVNULL).returncode == 0]: print(f"FAILS {name}: its wall lets it speak with what listens outside of its room, at {', '.join(met)}", flush=True); return False
    row = run.play(); said = (run.kept / "said.txt").read_text(errors="replace")
    if name == "furb" and row["done"] and torn(run.kept / "log"): print(f"FAILS furb {row['version']}: its agent read a traceback in a task that makes none, so a part of this build is broken", flush=True); return False
    print(f"{'works' if row['done'] else 'FAILS'} {name} {row['version']}: code {row['code']}, {row['s']} s, {row['calls']} calls, {row['input']} tokens in, {row['first_input']} of them in its first request, {row['usd']} dollars" + ("" if row["done"] else f"\n{said[-1500:]}"), flush=True); return row["done"]
  with concurrent.futures.ThreadPoolExecutor(len(names)) as side: sys.exit(not all([*side.map(one, names)]))


def online(held):
  """Waits until the host of the model answers, or until the round is held: False then. A network that was gone for forty minutes ended five runs, each of them twice."""
  if given["model"] == "known": return True
  host, pause = "chatgpt.com" if given["model"] in CHATGPT else MAKER[0], 2
  while not held.is_set():
    try: (trusted if given["lent"] else reach)(host).close(); return True
    except OSError as fault:
      if pause == 2: print(f"{host} does not answer, so no run begins until it does: {fault}", flush=True)
      held.wait(pause); pause = min(pause * 1.5, 60)
  return False


def play(rounds, harnesses):
  names, tasks, cannot = harnesses.split(","), asked(), CANNOT.get(given["model"], {}); had = collections.Counter((row["harness"], row["task"]) for row in shown(tasks)); todo = [(name, task) for n in range(int(rounds)) for task in tasks for name in names if had[name, task] <= n]; cost, paid = dearest([name for name, _ in todo]), spent()
  if not todo: sys.exit(f"nothing to play: {', '.join(names)} had {rounds} runs of each task already, with the label {given['label'] or 'of any'}. The number counts those too, so name a higher one")
  if never := [f"{name}: {cannot[name]}" for name in names if name in cannot]: sys.exit(f"no run on {given['model']} of " + "; ".join(never))
  if gone := [task for task in tasks if (python := BASE / (task.split("-")[0] + "-venv") / "bin/python").is_symlink() and not python.exists()]: sys.exit(f"the Python of {', '.join(gone)} is gone, so no test of them would run: `uv python install 3.13` brings it back")
  if given["model"] == "known": cost = 0
  if cost and paid + cost > BOUND: sys.exit(f"{len(todo)} runs cost {cost:.2f} dollars at most, and {paid:.2f} of {BOUND:g} are spent: play fewer, or let BENCH_BOUND name another bound")
  print(f"{len(todo)} runs cost {cost:.2f} dollars at most, and {paid:.2f} of {BOUND:g} are spent", flush=True); os.nice(int(os.environ.get("BENCH_NICE", 19))); port = served(names)  # a round of hours gives way to who builds here. At a load of 290 it gave way so far that tests stood still, tasks ended at their limit and a judge at his: one that somebody waits for takes 0
  held = threading.Event(); signal.signal(signal.SIGUSR1, lambda *_: held.set())
  def one(pair):
    try:
      for _ in range(2):
        if not online(held): return {"fault": "not begun"}
        if not (row := Run(*pair, given["model"], port).play()).get("broken"): break
      if str(row.get("broken", "")).startswith("it asked no model"): held.set()  # twice, so its program does not start in this room and each later run would end so: eight did before somebody looked
    except Exception as fault: row = {"harness": pair[0], "task": pair[1], "fault": f"{type(fault).__name__}: {fault}"[:900]}
    print(json.dumps({k: v for k, v in row.items() if k not in ("t", "label", "model", "version")}), flush=True); return row
  with concurrent.futures.ThreadPoolExecutor(int(given["at-once"])) as side: rows = [*side.map(one, todo)]
  print(f"{sum('fault' not in row for row in rows)} of {len(rows)} runs have a verdict, {spent():.3f} of {BOUND:g} dollars are spent")


# What the runs show


def shown(tasks): return [row for row in lines(RUNS) if not row.get("broken") and row["task"] in tasks and row["model"] == given["model"] and (not given["label"] or row["label"] in given["label"].split(","))]


def logs_of(run):
  """The log of each agent of a run of furb, without what sqlite lays beside one."""
  return [path for path in sorted((STORE / "runs" / run).glob("log*")) if path.name == "log" or path.name[3:].isdigit()]


def begun(run):
  """How late the first request of a run left, and the replies and dollars of each of its agents. No sum of tokens shows a start that waits, or one feature that was shared among copies."""
  model, says = next((row["model"] for row in lines(RUNS) if row["run"] == run), None), []
  for path in logs_of(run):
    said = [(at, words[0], words) for _, at, words in told(path)]
    asked, first = next((at for at, kind, words in said if kind == "ask" and words[1] != "setup"), None), next((at for at, kind, _ in said if kind == "reply"), None)
    if not says and asked and first: says.append(f"the first request left {first - asked:.1f} s after the ask")
    rows = replies(path); says.append(f"{[words[1] for _, kind, words in said if kind == 'created'][-1]} {len(rows)} replies" + (f" for ${sum(price(model, *row[:3]) for row in rows):.2f}" if model else ""))
  print(f"{run}: {', '.join(says)}")


def why(*runs):
  """The tokens of a run of furb by cause: a part of the past is paid again by each reply after it."""
  for run in runs: begun(run)
  cost, count, calls = collections.Counter(), collections.Counter(), r"\b(?:bash|read|write|ask|files)\("
  for log in [path for run in runs for path in logs_of(run)]:
    said = [(row, words[0], words) for row, _, words in told(log)]; born = max(row for row, kind, _ in said if kind == "created")
    past, asked, start, wrote, echo = [], {}, None, set(), {}
    for row, kind, words in said:
      if kind == "write": wrote.add(words[2])
      if kind == "reply":
        asked[f"reply{row}"] = past = [*past[:words[3]], *map(tuple, words[4])]
        for name, text in words[4]: echo[name, text] = sum(len(found[-1]) for path in wrote if (found := re.findall(rf"(?ms)^{re.escape(path)}, \d+ of \d+ lines(?:\. Changed [^\n]*)?\n(?:@.*?)?(?=^\S+, \d+ of \d+ lines|\Z)", text)))
        wrote = set()
      if kind != "done" or row < born or words[1] not in asked or not words[2] or not words[2][2]: continue
      parts, (code, _, one) = asked[words[1]], words[2]; sent, long = sum(one.get(k) or 0 for k in ("read", "written", "new")), sum(len(text) for _, text in parts)
      start = max(0, sent - long / 3.2) if start is None else start; each, seen = (sent - start) / max(1, long), set()
      cost["the start: rules and kits"] += start; cost["written by the model"] += one.get("out") or 0; count.update(replies=1, calls=len(re.findall(calls, code)), missed=(one.get("written") or 0) + (one.get("new") or 0))
      for name, text in parts:
        own = {line for line in text.splitlines() if len(line) > 12}
        cost["its own programs" if re.fullmatch(r"reply\d+", name) else "the request" if name.startswith(("ask", "room", "@")) else "told a second time" if len(own) > 3 and len(own & seen) > 0.6 * len(own) else "long results, over 2,000 tokens" if len(text) > 6400 and "reply" in name else "results" if "reply" in name else f"told by {name.split()[0].rstrip('0123456789')}"] += each * (len(text) - echo[name, text]); cost["what write() showed again"] += each * echo[name, text]; seen |= own
  for cause, n in cost.most_common(): print(f"{n / cost.total():6.1%} {n:12,.0f}  {cause}")
  print(dict(count))
  for path in [STORE / "runs" / run / "after.txt" for run in runs]: path.exists() and print(f"\n{path.parent.name} was asked what of furb held it up:\n{path.read_text(errors='replace').strip()}")


def table():
  """A row for each harness, then what furb takes over what each other takes, and on what it loses. Each run counts, and a task that was played more than once counts as one, by the mean of its runs.
  It fails while a harness that played lacks a task."""
  tasks = asked(); rows = shown(tasks); cannot = CANNOT.get(given["model"], {})
  of = lambda name, task=None: [row for row in rows if row["harness"] == name and task in (None, row["task"])]
  def likely(k, n, z=1.96):
    """Between which rates k of n lies in 95 of 100 draws, by Wilson."""
    mid, half = k / n + z * z / 2 / n, z * math.sqrt(k / n * (1 - k / n) / n + z * z / 4 / n / n); return f"{k / n:.0%} [{(mid - half) / (1 + z * z / n):.0%} {(mid + half) / (1 + z * z / n):.0%}]"
  def chance(a, n, b, m):
    """How often two harnesses that are equal differ by so much or more, by Fisher."""
    way = lambda x: math.comb(n, x) * math.comb(m, a + b - x) / math.comb(n + m, a + b); return sum(way(x) for x in range(max(0, a + b - m), min(n, a + b) + 1) if way(x) <= way(a) * 1.000001)
  def ratio(name, key):
    """What furb takes over what that harness takes: the geometric mean over the tasks that both played, and where it lies in 95 of 100 draws, by t. A run that asked nothing has no ratio, so the text then says how many tasks count."""
    both = [[statistics.mean(map(key, of(one, task))) for one in ("furb", name)] for task in tasks if of(name, task) and of("furb", task)]
    if len(logs := [math.log(a / b) for a, b in both if a and b]) < 2: return math.nan, "too few tasks"
    mid, half = statistics.mean(logs), T95[len(logs) - 2] * statistics.stdev(logs) / math.sqrt(len(logs))
    return math.exp(mid), f"{math.exp(mid):.2f} [{math.exp(mid - half):.2f} {math.exp(mid + half):.2f}]" + f" on {len(logs)}" * (len(logs) < len(both))
  used = {"tokens": lambda row: row["input"] + row["output"], "new and written tokens": lambda row: row["input"] - row["cached"] + row["output"], "dollars": lambda row: row["usd"], "seconds": lambda row: row["s"]}
  wrong, losses, over = [], [], []
  print(f"| {given['model']} | solved | rate, and where it lies | of the hidden tests | {' | '.join(task.split('-')[0] for task in tasks)} | tokens | new and written | dollars | seconds | calls |\n|{'---|' * (len(tasks) + 9)}")
  for name in sorted(HARNESSES, key=lambda name: -statistics.mean(row["reward"] for row in of(name)) if of(name) else 1):
    if not (mine := of(name)): print(f"| {name} | no run{': ' + cannot[name] if name in cannot else ''} |{' |' * (len(tasks) + 7)}"); continue
    if lacks := [task for task in tasks if not of(name, task)]: wrong.append(f"{name} has no run of {', '.join(lacks)}")
    solved, mean = sum(row["reward"] for row in mine), lambda key: statistics.mean(statistics.mean(map(key, of(name, task))) for task in tasks if of(name, task))
    print(f"| {name} | {solved} of {len(mine)} | {likely(solved, len(mine))} | {mean(lambda row: row['f2p_passed'] / row['f2p_total']):.0%} | {' | '.join(''.join('-+'[row['reward']] for row in of(name, task)) for task in tasks)} | {mean(used['tokens']) / 1e6:.2f} M | {mean(used['new and written tokens']) / 1e3:.0f} k | {mean(used['dollars']):.4f} | {mean(used['seconds']):.0f} | {mean(lambda row: row['calls']):.0f} |")
    if name == "furb" or not (ours := of("furb")): continue
    a = sum(row["reward"] for row in ours); worse = [f"{ratio(name, key)[0]:.2f} times its {what}" for what, key in used.items() if ratio(name, key)[0] > 1.05]
    over.append(f"| {name} | {sum(bool(of(name, task) and of('furb', task)) for task in tasks)} | {' | '.join(ratio(name, key)[1] for key in (used | {'calls': lambda row: row['calls']}).values())} |")
    if a / len(ours) < solved / len(mine): worse.insert(0, f"{a} of {len(ours)} solved against {solved} of {len(mine)}, which equal ones show in {chance(a, len(ours), solved, len(mine)):.0%} of the draws")
    losses.append(f"furb loses to {name} on: " + "; ".join(worse) if worse else f"furb loses to {name} on nothing")
  if over: print("\nWhat furb takes over what the other takes, and where it lies. One that holds 1 shows no difference.\n", f"| furb over | tasks | {' | '.join(used)} | calls |", f"|{'---|' * (len(used) + 3)}", *over, sep="\n")
  if ended := sum(row["model"] == given["model"] and bool(row.get("broken")) for row in lines(RUNS)): print(f"\n{ended} runs that the machine or the network ended are left out")
  print("", *losses, *[f"FAULT {one}" for one in wrong], sep="\n"); sys.exit(bool(wrong))


def size(value):
  """The o200k tokens of a part, which are not those of the model but the same for all."""
  import tiktoken
  return len(tiktoken.get_encoding("o200k_base").encode(value if isinstance(value, str) else json.dumps(value, ensure_ascii=False), disallowed_special=())) if value else 0


def last(run):
  """The last request of a run, as the turns of a talk. The meter alone keeps it."""
  if not (kept := STORE / "bodies" / run / "last.json.gz").exists(): sys.exit(f"no request of {run} is kept: only a run on {', '.join(CHATGPT)} goes through the meter, and it stays on the machine that played it")
  body, turned = json.loads(gzip.decompress(kept.read_bytes())), []
  for one in body["input"]:
    kind = one.get("type") or "message"
    if kind == "message": turned.append({"role": one["role"], "content": one["content"]})
    elif kind == "reasoning": turned.append({"role": "assistant", "reasoning": "\n".join(part["text"] for part in one.get("summary") or [])})
    elif kind.endswith("_output"): turned.append({"role": "tool", "content": one["output"]})
    else: turned.append({"role": "assistant", "tool_calls": [{"function": {"arguments": one.get("arguments") or json.dumps({"input": one.get("input") or one.get("action")})}}]})
  return body | {"system": body.get("instructions") or "", "messages": turned}


def turns(run, *which):
  """Each turn of the last request of a run with its tokens, and those of its lines that stood in an earlier turn already. The turns that which numbers are printed whole."""
  seen, read, twice = set(), 0, 0
  for n, turn in enumerate(last(run)["messages"]):
    said = turn.get("content") or ""
    text = said if isinstance(said, str) else "\n".join(str(b.get("text") or b.get("thinking") or b.get("content") or "\n".join(map(str, (b.get("input") or {}).values()))) for b in said)
    text += "".join("\n" + "\n".join(map(str, json.loads(call["function"]["arguments"]).values())) for call in turn.get("tool_calls") or [])
    rows = [row for line in text.splitlines() if len(row := re.sub(r"^[@\d\s:|]+", "", line)) > 12] if turn["role"] != "assistant" and n > 1 else []
    again = sum(size(row) for row in rows if row in seen); read += sum(map(size, rows)); twice += again; seen |= {*rows}
    if str(n) in which: print(f"--- {n} {turn['role']}\n{text}")
    elif not which: print(f"{n:4} {turn['role']:9} {size(text):6} {f'{again} stood already' if again else '':20} {text.strip()[:100]!r}")
  if not which: print(f"{read} tokens read, {twice} of them in lines that stood already")


def parts(*runs):
  """Counts the last request of a run by what each part of it is."""
  for run in runs:
    body, sums, most = last(run), collections.Counter(), []
    sums["rules"] += size(body["system"]); sums["tools"] += size(body.get("tools"))
    for n, turn in enumerate(body["messages"]):
      blocks = turn["content"] if isinstance(turn.get("content"), list) else [{"type": "text", "text": turn.get("content") or ""}]
      for block in blocks:
        kind = block.get("type"); text = block.get("text") or block.get("thinking") or block.get("content") or block.get("input") or ""
        what = {"system": "rules", "developer": "rules", "tool": "read"}.get(turn["role"]) or ("read" if kind == "tool_result" else "thought" if kind == "thinking" else "written" if turn["role"] == "assistant" else "read" if n > 2 else "task")
        sums[what] += size(text); most.append((size(text), what, n, str(text)[:90].replace("\n", " ")))
      sums["written"] += size(turn.get("tool_calls")); sums["thought"] += size(turn.get("reasoning_content") or turn.get("reasoning")) or size(turn.get("reasoning_details"))
    print(run, dict(sums), "turns", len(body["messages"]), "tools", len(body.get("tools") or [])); [print("   ", *one) for one in sorted(most, reverse=True)[:8]]


def asked():
  """The tasks that --tasks names, each by its first word or more, or all."""
  names = [next((one for one in TASKS if one.startswith(word)), None) for word in given["tasks"].split(",")] if given["tasks"] else [*TASKS]
  if None in names: sys.exit(f"--tasks knows {', '.join(TASKS)}")
  return names


given = {"model": "sonnet", "tasks": "", "at-once": "6", "furb": "~/.local/bin/furb", "root": "", "label": "", "kits": "", "token": "", "login": "~/.codex/auth.json", "lent": ""}
if __name__ == "__main__":
  for kind in (signal.SIGTERM, signal.SIGINT, signal.SIGHUP): signal.signal(kind, stopped)
  words, todo = [], sys.argv[1:]
  while todo:
    one = todo.pop(0)
    if one[:2] == "--" and one[2:] in given and todo: given[one[2:]] = todo.pop(0)
    else: words.append(one)
  if given["model"] == "known": RUNS = STORE / "known.jsonl"  # what cost nothing and shows nothing of a model is no run of a round
  given["furb"] = os.path.realpath(os.path.expanduser(given["furb"])); given["root"] = os.path.realpath(os.path.expanduser(given["root"] or os.path.dirname(given["furb"])))  # as `walls` compares them
  {one.__name__: one for one in (prepare, smoke, lend, play, finish, table, rejudge, why, clock, parts, turns, ends)}.get(words[0] if words else "", lambda *_: sys.exit(__doc__))(*words[1:])
