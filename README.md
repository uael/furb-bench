# furb-bench

The same real coding tasks in [furb](https://github.com/uael/furb), Claude Code, Codex and Pi, on the same model, judged by tests that no agent sees.

## Measured

Ten feature requests in ten open source repositories. The tasks are from [DeepSWE](https://github.com/datacurve-ai/deep-swe). They were chosen before the first run: we sorted all tasks by the hash of their names and took the first ten from ten different repositories that can run on a Mac. Each model works at medium effort, and each agent has one try for each task. Cost is at list price. Cost and replies are averages for each task:

<!-- made by measured.py -->
<picture><source media="(max-width: 767px) and (prefers-color-scheme: dark)" srcset="measured-narrow-dark.svg"><source media="(max-width: 767px)" srcset="measured-narrow.svg"><source media="(prefers-color-scheme: dark)" srcset="measured-dark.svg"><img src="measured.svg" alt="Claude Sonnet 5.6: furb solved 8 of 10 for $0.48 and 11 replies, Claude Code solved 8 of 10 for $0.74 and 11 replies, Pi solved 9 of 10 for $0.54 and 9 replies. Claude Opus 5.6: furb solved 7 of 10 for $1.16 and 8 replies, Claude Code solved 7 of 10 for $1.70 and 10 replies, Pi solved 8 of 10 for $1.31 and 8 replies. GPT-6.3 Astra: furb solved 8 of 10 for $0.88 and 27 replies, Codex solved 8 of 10 for $1.55 and 43 replies."></picture>

<details>
<summary>The same numbers as a table</summary>

| Model | Agent | Solved | Cost | Replies |
|---|---|---|---|---|
| Claude Sonnet 5.6 | furb 0.5.0 | 8 of 10 | $0.48 | 11 |
|  | Claude Code 2.1.357 | 8 of 10 | $0.74 | 11 |
|  | Pi 1.10.0 | 9 of 10 | $0.54 | 9 |
| Claude Opus 5.6 | furb 0.5.0 | 7 of 10 | $1.16 | 8 |
|  | Claude Code 2.1.357 | 7 of 10 | $1.70 | 10 |
|  | Pi 1.10.0 | 8 of 10 | $1.31 | 8 |
| GPT-6.3 Astra | furb 0.5.0 | 8 of 10 | $0.88 | 27 |
|  | Codex 0.180.0 | 8 of 10 | $1.55 | 43 |

</details>
<!-- end of what measured.py makes -->

What these numbers do not say:

- **Who solves more.** Ten tasks are too few for that. They do show the cost.
- **That each lost task was done wrong.** The judge of DeepSWE refuses right work in at least 23 of its 113 tasks, as [Epoch AI found](https://epoch.ai/benchmarks/deepswe/review). Four of our ten are among these: etree, obsidian, task and testem. It happened here too. With Opus, Claude Code and Pi passed all 52 hidden tests of etree and lost it, because the judge took away their `diff_test.go`, which their `merge_test.go` needed. furb with Opus, and furb and Codex with Astra, lost testem by 1 of 90 hidden tests: it wants the word "invalid" in a warning, and the task leaves the words open. Without these four tasks furb and Claude Code each solved 5 of 6 with Sonnet and 5 of 6 with Opus, and Pi all 6 with both. With Astra furb and Codex solved all 6. The order of the agents stays the same, in cost too.
- **That furb had never seen these tasks.** Earlier builds of furb played them while it was made, and what went wrong there changed furb. No run of those builds is counted here.
- **Who is faster.** The Mac had other work beside them.

With Sonnet and Opus furb, Claude Code and Pi played side by side, in the same hours of 28 December 2026. We named this round before its first run, and it counts however it ended. With Astra furb played on 27 December and Codex on 24 December. `./bench.py table --model opus --label v0.5.0` counts the numbers again from `runs.jsonl`, which also holds the 65 runs of Claude Code and Pi from 23 to 25 December: in many of those the Mac was so busy that the agent ran into its limit of 30 minutes.

## Long work in one session

Real work goes on in one session for hours. So here one session carries a real repository through 9 to 11 of its next features, one after the other, with no reset. The repositories, the specifications, the hidden tests and the judge are those of [SWE-Milestone](https://github.com/DeepCommit-ai/SWE-Milestone). furb and Pi 1.10.0 each did every repository twice, with Claude Sonnet 5.6 at medium effort. Cost is at list price, for one session:

| Repository | Features | furb | Pi | Largest context of furb | Largest context of Pi |
|---|---|---|---|---|---|
| ripgrep, in Rust | 11 | $2.92 | $4.99 | 240k tokens | 446k tokens |
| navidrome, in Go and React | 9 | $6.16 | $10.00 | 241k tokens | 860k tokens |
| go-zero, in Go | 11 | $3.37 | $5.13 | 229k tokens | 462k tokens |

**furb cost 38% less for each feature**, with a 95% interval from 31% to 44%. **It saves more the longer a session gets**: 23% on the first three features of a session, and 54% on the last three. A past that grows is read again with each request. furb makes it shorter on the way, and Pi had no reason to, since this model holds 1 million tokens.

What these numbers do not say:

- **Who solves more.** The benchmark's judge says 21 of 46 for furb and 24 of 46 for Pi. It lays the work of a session over the known solution, so a file with another name stands there twice and nothing builds. The benchmark has a step against that, which is off by default. With it the count is 24 for furb and 22 for Pi, but we decided on that count after we had seen the first one. Both differences are too small to mean anything.
- **How each feature was judged.** For 8 of the 31 features the judge refuses the benchmark's own solution, or accepts the code from before it. Their cost counts, their verdict does not.
- **That furb had never seen this work.** An earlier build of furb had played go-zero. No session of it is counted here.
- **What another model or a first start of furb would cost.** This is one model, two sessions for each repository, and a furb with four of its kits: [this commit](https://github.com/uael/furb/commit/0ee7b7f56), one day after 0.5.0.
- **Who is faster.** The Mac had other work beside them.

We wrote down the plan before the first run, with what would refute it: it is the head of `long.py`, which also names the two repairs that we made while it ran. `./long.py table --model sonnet --label 0ee7b7f56` counts everything again from `long.jsonl`.

## Play it for nothing

You need a Mac with git, uv, npm and go, and an installed furb:

```sh
./bench.py prepare furb --tasks etree
./bench.py smoke furb --model known
./bench.py play 1 furb --model known --tasks etree
```

`known` is no model: a script in its place gives the known solution. So this proves that furb runs in its closed room and that the hidden tests judge what it left, and it says nothing of how well a model works in it.

## Play it with a model

This spends money, or what your subscription has left. No round begins that could pass `BENCH_BOUND` dollars at list price, 10 when you say nothing. The file for `--token` holds what `claude setup-token` gives you.

```sh
./bench.py prepare furb,claude,pi
./bench.py smoke furb,claude,pi --token ~/claude.token
./bench.py play 1 furb,claude,pi --label mine --token ~/claude.token
./bench.py table --label mine
```

`./bench.py` says each command, model and option.

## What is fair about it

- Each agent gets the same facts: the model, its effort, its window and its longest reply. All else stays as it ships, but for the search of the web, which is off.
- Each run has a closed room: no network but for the model, and no file outside. The solutions are public, and three agents took one while the room was open.
- A run that the machine or the network ended is no run of its agent, and a loss of furb stands in the same table as a gain.
- The judge is the one of DeepSWE. We change only its paths.

## What is in here

| File | What it is |
|---|---|
| `bench.py` | prepares the tasks, plays them, judges them and counts |
| `runs.jsonl` | each run behind the numbers above |
| `measured.py` | draws the chart and the table above from these runs |
| `long.py`, `judge/` | play and judge the long work in one session |
| `long.jsonl` | each feature of it, with both verdicts |
| `marathon.py` | plays one task of eight hours, to learn what such a task costs, and has no numbers here yet |
| `texts.py`, `texts.toml` | hold a changed text of furb against the one before it, on what only a real model shows |
| `tokens.py` | say what the replies of your own sessions of furb cost, on which texts it went, and why the cache missed |
