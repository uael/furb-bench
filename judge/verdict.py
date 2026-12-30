"""verdict.py STORE REPOSITORY IMAGE FEATURE CLONE START OUT: the verdict of SWE-Milestone, by its own code, on the commit that the tag agent-impl-FEATURE of a clone names.

It asks `docker exec` for what an agent committed. The `docker` beside this file answers that for one name from the clone, and leaves all else to the real one. Run it in the environment of their harness."""
import json, os, pathlib, shutil, sys
store, repo, image, feature, clone, start, out = sys.argv[1:]; store, out = pathlib.Path(store), pathlib.Path(out); sys.path.insert(0, str(store / "harness"))
os.environ |= {"REAL_DOCKER": shutil.which("docker"), "PATH": f"{pathlib.Path(__file__).resolve().parent}:{os.environ['PATH']}", "LOCAL_IMAGE": image, "LOCAL_AT": str(pathlib.Path(clone).resolve())}
from harness.e2e.run_milestone import MilestoneRunner

data = store / "data" / repo; runner = MilestoneRunner(data, feature, data / "srs" / feature / "SRS.md", out / feature, trial_name=out.parent.name)
runner._snapshot_baseline_commit = start; os.environ["LOCAL_NAME"] = runner.container_name
got = runner._run_evaluation(runner._extract_snapshot()).to_dict(); path = next(out.rglob("evaluation_result_filtered.json"), None)
got = json.loads(path.read_text()) if path else got; told = got["test_summary"]  # their filter leaves out tests that fail by chance, or that no specification tells of
own = {side: sum(told.get(f"{kind}_{side}") or 0 for kind in ("fail_to_pass", "none_to_pass")) for side in ("achieved", "required")}
wrong = got.get("infrastructure_failure") or got.get("infra_invalid_reason") or ""
(out / "verdict.json").write_text(json.dumps({"solved": bool(got["resolved"]), "own": own["achieved"], "of": own["required"], "broke": (told.get("pass_to_pass_failed") or 0) + (told.get("pass_to_pass_missing") or 0), "stood": told.get("pass_to_pass_required"), "builds": bool(got.get("patch_successfully_applied")), "sweeps": "SWE_MILESTONE_RESIDUE_PRUNE" in os.environ} | ({"wrong": wrong} if wrong else {})))
