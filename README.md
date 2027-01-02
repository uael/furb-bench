# furb-bench

The same real coding tasks in [furb](https://github.com/uael/furb), Claude Code, Codex and Pi, on the same model, judged by tests that no agent sees.

## Measured

Twenty-six feature requests in 26 open source repositories, from [DeepSWE](https://github.com/datacurve-ai/deep-swe), played by furb and Pi side by side in two rounds on 2 January 2027. Ten of them are [the ten below](#ten-tasks-with-claude-code-and-codex). The other sixteen come next in the same order, by the same rule, and were chosen before any of them was played in these rounds. Each model works at medium effort, and each agent has one try for each task in each round, so 52 tries with each model. Cost is at list price. Cost and replies are averages for each task:

<!-- measured by measured.py -->
<picture><source media="(max-width: 767px) and (prefers-color-scheme: dark)" srcset="measured-narrow-dark.svg"><source media="(max-width: 767px)" srcset="measured-narrow.svg"><source media="(prefers-color-scheme: dark)" srcset="measured-dark.svg"><img src="measured.svg" alt="Claude Sonnet 5.6: furb solved 41 of 52 for $0.46 and 10 replies, Pi solved 41 of 52 for $0.59 and 11 replies. GPT-6.2 Sol: furb solved 35 of 52 for $0.31 and 18 replies, Pi solved 37 of 52 for $0.38 and 33 replies."></picture>

<details>
<summary>The same numbers as a table</summary>

| Model | Agent | Solved | Cost | Replies |
|---|---|---|---|---|
| Claude Sonnet 5.6 | furb 0.6.0 | 41 of 52 | $0.46 | 10 |
|  | Pi 1.10.0 | 41 of 52 | $0.59 | 11 |
| GPT-6.2 Sol | furb 0.6.0 | 35 of 52 | $0.31 | 18 |
|  | Pi 1.10.0 | 37 of 52 | $0.38 | 33 |

</details>
<!-- end of measured -->

**furb cost 22% less than Pi with Sonnet, and 17% less with Sol.** That compares the sums over both rounds, and the 95% intervals go from 18% to 26% and from 13% to 21%. furb was the cheaper one on 24 of the 26 tasks with Sonnet and on 23 with Sol. For each solved task furb cost $0.58 and Pi $0.75 with Sonnet, and $0.46 and $0.53 with Sol.

Each round alone, with the average cost of a task:

| Model | Agent | First round | Second round |
|---|---|---|---|
| Claude Sonnet 5.6 | furb | 20 of 26 for $0.45 | 21 of 26 for $0.47 |
|  | Pi | 21 of 26 for $0.61 | 20 of 26 for $0.57 |
| GPT-6.2 Sol | furb | 19 of 26 for $0.32 | 16 of 26 for $0.31 |
|  | Pi | 18 of 26 for $0.38 | 19 of 26 for $0.38 |

furb cost 27% less with Sonnet in the first round and 17% less in the second, and 15% and 18% less with Sol.

What these numbers do not say:

- **Who solves more.** With Sonnet both solved 41 of 52. With Sol Pi solved two more, which chance alone often brings. In 10 pairs of tries only one of the two solved the task: furb in 4, Pi in 6. Three of these losses say little about the code. In one of furb with Sonnet, on ytt, a safety check of Claude refused to go on, and furb delivered nothing. No run of Pi met such a refusal, and what furb itself sends may have caused it. In one of Pi with Sol, on etree, all 52 hidden tests passed, but the 15 older tests did not build: a test file of Pi uses helpers from another one of its own, which the judge had replaced by the hidden tests. In one of furb with Sol, on goreleaser, the hidden tests expect a plain value where furb had put a pointer, which the task does not say. All three count as lost. kombu is a real weakness of furb: in all judged runs with Sonnet that were not replaced, those outside the two rounds too, Pi solved it in 8 of 8 and furb in 8 of 19, over several builds. furb passed 84 of the 85 tests each time that it lost.
- **What furb cost to the cent.** furb stops some replies before they end, and then no provider says how much they wrote. That was 17 of its 511 requests with Sonnet and 110 of 918 with Sol, and none of Pi's. We count such a reply as if it had written at the fastest speed of its run, and with Sol we also have to reckon what it read. These replies are 8% of what furb cost here with Sonnet and 16% with Sol. `round1-requests.jsonl` and `round2-requests.jsonl` hold every request, and `./counted.py round2-requests.jsonl` adds up those of a round. The intervals above leave this guess out: if the stopped replies wrote twice as much as we count, furb cost 18% less with Sonnet and 11% less with Sol.
- **What a first session costs.** Runs followed each other within minutes, so the first request of a run could read from the cache what an earlier run had sent. That helps furb more, since it begins with a longer text. With nothing in the cache at the start, furb would have cost 20% less than Pi with Sonnet and 14% less with Sol.
- **That furb had never seen these tasks.** Earlier builds played the first ten, and anko and ts-pattern of the others, and what went wrong there changed furb. By the second round furb had played all 26 in the first one. The runs of furb that count here are of two builds, 52 of each: 7236cfc25 in the first round and 5fc6e4d9a in the second. Both are trials of 0.6.0 and not the release itself. In the code that runs an agent, the second differs in how a new session waits for its setup to end.
- **That this was the first try.** Some hours earlier another build played seven of the first ten tasks beside Pi. furb solved 6 with Sonnet and 4 with Sol, Pi 7 and 5. We changed furb after that. Two more builds played four of these tasks with Sol, and solved 1 and 2 of them. Then we began anew with all 26 tasks and a fourth build. `runs.jsonl` holds those runs with the labels `r2`, `r2-kombu`, `sol-mend` and `sol-mend2`, and what we tried on furb after the first round with labels that begin with `trial`. In those trials furb played tomlkit three more times, and kombu and others again. None of them counts in the table. Every run of the second round counts.
- **That nothing was played again.** In that first try a connection was cut, so both agents played their seven tasks with Sonnet once more, and the earlier runs are marked as replaced. Each agent had solved 6 of 7 in them. In the first round two runs of Pi on pebble with Sol broke off when their connection failed, and its third one counts. It began 19 minutes after that of furb. For 33 of the 208 runs, 17 of furb and 16 of Pi, the judge played the hidden tests three times, and a test that passed once counts as passed. The judge of pebble leaves out three tests that build blocks of over 4 GB, for both agents.
- **Which tasks were passed over.** Between the tenth task and the last one stand 13 that we did not play. testem-per-launcher-reports and obsidian-linter-link-format-conversion are from a repository that is there already. wasmi, fd and pest need Rust. drizzle-orm did not install, and the judge of mobly refused the known solution. For cliffy, igel, prometheus, gql, langchain and arcane we kept no note of the reason.
- **What we asked furb afterwards.** Once a task is judged, we ask furb in the same session what held it up. Pi gets no such question, so its cost is left out here: $1.05 for both rounds with Sonnet and $0.52 with Sol.

## Ten tasks, with Claude Code and Codex

Ten feature requests in ten open source repositories. The tasks are from [DeepSWE](https://github.com/datacurve-ai/deep-swe). They were chosen before their first run: we sorted all tasks by the hash of their names and took the first ten from ten different repositories that a Mac plays with git, uv, npm, pnpm and go alone, and whose judge passes the known solution and refuses an unchanged project. Each model works at medium effort, and each agent has one try for each task. Cost is at list price. Cost and replies are averages for each task:

<!-- ten by measured.py -->
<picture><source media="(max-width: 767px) and (prefers-color-scheme: dark)" srcset="ten-narrow-dark.svg"><source media="(max-width: 767px)" srcset="ten-narrow.svg"><source media="(prefers-color-scheme: dark)" srcset="ten-dark.svg"><img src="ten.svg" alt="Claude Sonnet 5.6: furb solved 8 of 10 for $0.49 and 11 replies, Claude Code solved 8 of 10 for $0.74 and 11 replies, Pi solved 9 of 10 for $0.54 and 9 replies. Claude Opus 5.6: furb solved 7 of 10 for $1.22 and 8 replies, Claude Code solved 7 of 10 for $1.70 and 10 replies, Pi solved 8 of 10 for $1.31 and 8 replies. GPT-6.3 Astra: furb solved 8 of 10 for $0.89 and 27 replies, Codex solved 8 of 10 for $1.55 and 43 replies."></picture>

<details>
<summary>The same numbers as a table</summary>

| Model | Agent | Solved | Cost | Replies |
|---|---|---|---|---|
| Claude Sonnet 5.6 | furb 0.5.0 | 8 of 10 | $0.49 | 11 |
|  | Claude Code 2.1.357 | 8 of 10 | $0.74 | 11 |
|  | Pi 1.10.0 | 9 of 10 | $0.54 | 9 |
| Claude Opus 5.6 | furb 0.5.0 | 7 of 10 | $1.22 | 8 |
|  | Claude Code 2.1.357 | 7 of 10 | $1.70 | 10 |
|  | Pi 1.10.0 | 8 of 10 | $1.31 | 8 |
| GPT-6.3 Astra | furb 0.5.0 | 8 of 10 | $0.89 | 27 |
|  | Codex 0.180.0 | 8 of 10 | $1.55 | 43 |

</details>
<!-- end of ten -->

What these numbers do not say:

- **Who solves more.** Ten tasks are too few for that. They do show the cost.
- **What Claude Code costs with an API key.** We played on a subscription, where Claude Code keeps its cache for one hour, which costs more to write. With an API key it keeps it for five minutes, as furb and Pi do. The same requests would then have cost about $0.60 with Sonnet and $1.40 with Opus. furb cost 19% and 13% less than that, in place of 34% and 28%.
- **How another ten would look.** Five tasks that come before the tenth in the order of the hash were passed over: oxvg needs Rust, claude-code-by-agents needs Bun and eicrud needs MongoDB. For numba and vitest we kept no note of the reason. Our record holds no run of these five. It does hold five other tasks of DeepSWE that we played on the same day before the first of the ten: awilix with furb, Claude Code and Pi, and anko, httpx, updo and ts-pattern with furb.
- **That each lost task was done wrong.** The judge of DeepSWE refuses right work in at least 23 of its 113 tasks, as [Epoch AI found](https://epoch.ai/benchmarks/deepswe/review). Four of our ten are among these: etree, obsidian, task and testem. It happened here too. With Opus, Claude Code and Pi passed all 52 hidden tests of etree and lost it, because the judge took away their `diff_test.go`, which their `merge_test.go` needed. furb with Opus, and furb and Codex with Astra, lost testem by 1 of 90 hidden tests: it wants the word "invalid" in a warning, and the task leaves the words open. Without these four tasks furb and Claude Code each solved 5 of 6 with Sonnet and 5 of 6 with Opus, and Pi all 6 with both. With Astra furb and Codex solved all 6. The order of the agents stays the same, in cost too.
- **That furb had never seen these tasks.** Earlier builds of furb played them while it was made, and what went wrong there changed furb. No run of those builds is counted here.
- **Who is faster.** The Mac had other work beside them.
- **What furb cost to the cent.** It sometimes stops a reply before its end, and the provider then does not say how much that reply wrote. That was 1 of 110 replies here with Sonnet, 2 of 76 with Opus and 2 of 273 with Astra. We estimate it from its seconds and the mean speed of the run, which comes out 10 to 16% too low for a long reply. Until 31 December 2026 we left out what such a reply wrote, and also the small requests by which furb keeps its cache alive. Counted anew, furb cost 5% more here with Opus, and at most 2% more in every other number of this part and the next.

With Sonnet and Opus furb, Claude Code and Pi played side by side, in the same hours of 28 December 2026. We named this round before its first run, and it counts however it ended. Three runs were stopped before any answer and begun anew, so they have no row. With Astra furb played on 27 December and Codex on 24 December. `./bench.py table --model opus --label v0.5.0` counts the numbers again from `runs.jsonl`, which also holds the 65 runs of Claude Code and Pi from 23 to 25 December. Nine of those, all with Opus, ended at their limit of 30 minutes on a busy Mac.

## Long work in one session

Here one session carries a real repository through 9 to 11 of its next features, one after the other, with no reset. The repositories, the specifications, the hidden tests and the judge are those of [SWE-Milestone](https://github.com/DeepCommit-ai/SWE-Milestone). furb and Pi 1.10.0 each did every repository twice, with Claude Sonnet 5.6 at medium effort. A session worked for 17 to 59 minutes. This is what one session cost at list price, and the largest context that it reached:

| Repository | furb | Pi |
|---|---|---|
| ripgrep, in Rust, 11 features | $2.96, 256k tokens | $4.99, 446k tokens |
| navidrome, in Go and React, 9 features | $6.25, 324k tokens | $10.00, 860k tokens |
| go-zero, in Go, 11 features | $3.41, 258k tokens | $5.13, 462k tokens |

**furb cost 38% less for each feature on average**, with a 95% interval from 31% to 44%, and it was cheaper at each of the 31. The gap grows with the session: 24% on its first three features, and 55% on its last three. The whole past is read again with each request, and the past of Pi keeps growing.

Both agents can shorten their past. furb does it above 250k tokens, and Pi when the model is nearly full, which for this model means 1 million. So we played every repository twice more with Pi at 250k, and twice more with furb at 600k. With Pi at 250k, three quarters of the dollars saved are gone:

| Where the past is shortened | furb for each feature | furb for whole sessions |
|---|---|---|
| each where it ships: furb 250k, Pi 1 million | 38% less than Pi (31% to 44%) | 37% less |
| both above 250k | 20% less (13% to 27%) | 12% less |
| furb above 600k, Pi above 1 million | 30% less (22% to 37%) | 30% less |
| furb above 600k, Pi above 250k | 11% less (2% to 19%) | 2% less |

In the middle column each feature counts the same, and the brackets hold the 95% interval. The last column adds up the dollars, so the dear features weigh more.

At the same limit furb was cheaper at 26 of the 31 features, and we could not see the gap grow with the session. It was 29% for each feature of ripgrep, 19% for go-zero and 11% for navidrome, where a whole session of furb cost slightly more, $6.25 beside $6.16. The dollars of Pi at this limit leave out the 11 requests that wrote its summaries, because nothing logged them. We estimate at least $0.50 for all of them, beside the $28.74 that we counted, so furb saved more than the two rows with Pi at 250k say.

If you stay with Pi, you can have much of this. We put `{"compaction": {"reserveTokens": 750000}}` into its `settings.json`, and a session then cost $4.19 for ripgrep, $6.16 for navidrome and $4.03 for go-zero, 29% less than before.

What these numbers do not say:

- **Who solves more.** On the 25 features that count, in two sessions each, furb solved 22 of 50 and Pi 24. With both above 250k it was 22 and 21, and with furb at 600k 22 and 24. That is too close to tell them apart: the whole gap of two is one feature of go-zero. The judge lays the work of a session over the benchmark's own solution, so when both define the same thing in files of different names, that part no longer builds. The benchmark has a step against this and ships with it off. We judged with it on as well, after we had seen a first count: furb 25, Pi 23, Pi at 250k 23, furb at 600k 23. The step is no cleaner judge: one solution of Pi passes without it and fails with it. Our plan goes by the judge as it ships, and asked that furb solve at most three fewer than Pi. That holds in each row.
- **That another repository would show the same.** The intervals are over 31 features, and these come from three repositories. Counted by repository, the first and the third row of the second table hold for another one, 38% less (31% to 43%) and 30% less (12% to 44%). The two with Pi at 250k do not: they go from 39% less to 6% more, and from 37% less to 27% more. The rows of the second table share sessions, so they are not three separate proofs.
- **How each feature was judged.** Of the 31 features 25 count. For four of go-zero the judge cannot build the benchmark's own solution, and two of ripgrep pass before anybody worked on them. The cost of these six counts, their verdict does not: `proof.jsonl` holds the checks. Machines of GitHub judged each of the 25 twice in each session, and a third time where the two verdicts differed.
- **That furb had never seen this work.** An earlier build of furb had played go-zero, and furb with a smaller model had tried ten features of ripgrep shortly before the round. None of these sessions is counted here.
- **What another model or a first start of furb would cost.** This is one model, two sessions for each repository and limit, and a furb with four of its kits: [this commit](https://github.com/uael/furb/commit/0ee7b7f56), one day after 0.5.0. Pi asked Claude through [pi-claude-session](https://github.com/uael/pi-claude-session), which comes from the author of furb.
- **Who is faster.** The Mac had other work beside them.

We wrote down the plan of each round before its first run, with what would refute it. Both are in the head of `long.py`, with each repair that we made since. The first plan came online after its round, the second one before. Once `./long.py prepare` ran, `./long.py table --model sonnet furb@0ee7b7f56,pi@0ee7b7f56-250k` counts the second row again from `long.jsonl`, and the other three in the same way.

## One hard task

[SWE-Marathon](https://arxiv.org/abs/2606.07682) gives one task that its authors say an expert needs 8 hours for: a kernel for a simulated processor that takes 147,734 cycles, rewritten to take under 900. furb and Pi 1.10.0 each tried it once, with Claude Sonnet 5.6 at medium effort, side by side, in the kits and the closed room of the long sessions above, each with 8 hours and 40 dollars. We ran its judge on 12 random inputs, each on a kernel built anew, and count the slowest.

| | furb | Pi |
|---|---|---|
| Cycles, below 900 to pass | 1,031 | 911 |
| Time | 1h 14m | 2h 31m |
| Cost | about $2.11 | $7.94 |

Neither passed: Pi ended 11 cycles above 900, furb 131. About $0.71 of the cost of furb is an estimate, for one reply that it stopped after nine minutes. About $3.70 of the cost of Pi is its own past, written again: its cache lives for five minutes, and it ran out while Pi waited for its own commands, once for 39 minutes. With a cache of one hour Pi would have cost about $4.70. The five minutes are the choice of pi-claude-session, by the author of furb, and they made Pi cheaper in the long sessions above. furb keeps its cache alive by small requests while it waits, which are in its cost. The Mac had other work beside them. This is one try of each, reported as it ended: it shows what such a task costs and how it can go, not which one is better at it.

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

The Harness Leaderboard comparison with Pi used furb v0.5.2290 with one `python` function definition in its model requests. It does not measure tool-free furb.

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
| `long.jsonl` | each feature of it with its cost, and both verdicts on those that count |
| `proof.jsonl` | what the judge says of the benchmark's own solutions, and of the code before them |
| `marathon.py` | plays the one hard task |
| `marathon.jsonl` | what each session of it cost, and how it ended |
| `texts.py`, `texts.toml` | hold a changed text of furb against the one before it, on what only a real model shows |
| `tokens.py` | say what the replies of your own sessions of furb cost, on which texts it went, and why the cache missed |
