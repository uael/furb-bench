"""furb and Pi as agents of Harbor, for board.py: `harbor run --agent boxes:Furb`. Each asks the meter of its machine, BOARD_URL, and gets the facts of the model that the board gives to all."""
import os, shlex

from harbor.agents.installed.base import BaseInstalledAgent, with_prompt_template
from harbor.agents.installed.pi import Pi as Shipped

HOME = "/logs/agent/furb"  # there, so that its log is outside also when the time of a task ends furb


class Furb(BaseInstalledAgent):
  @staticmethod
  def name(): return "furb"
  def get_version_command(self): return "furb --version"

  async def install(self, environment):
    """The program of a release and its settings, as somebody has them who gave his key of OpenRouter, and Python for the 18 boxes of a bare Ubuntu, as Harbor brings Node for Pi. It starts once here, as the npm of Pi runs here: the first start of all compiles its Python. That home stays in /tmp, since a slow box still writes into it when its session is over."""
    await environment.upload_dir(os.environ["BOARD_FURB"], "/opt/furb")
    settings = 'model = "openrouter/%s/%s"\n[kits.providers]\naccounts = [{ name = "bench", of = "openrouter", url = "%s" }]\n' % (os.environ["BOARD_MODEL"], os.environ["BOARD_EFFORT"], os.environ["BOARD_URL"])
    await self.exec_as_root(environment, "chmod -R a+rX /opt/furb && ln -sf /opt/furb/furb /usr/local/bin/furb && { command -v python3 || { apt-get update -qq && DEBIAN_FRONTEND=noninteractive apt-get install -y -qq python3; }; }")
    await self.exec_as_agent(environment, f"mkdir -p {HOME} && printf %s {shlex.quote(settings)} > {HOME}/furb.toml && export FURB_HOME=$(mktemp -d) && time (furb begin first && furb run first 'print(40 + 2)' && furb end first && furb restart)")

  @with_prompt_template
  async def run(self, instruction, environment, context):
    """The words of the task stand in no command line, or a `pkill -f` of an agent for a word of its task ends furb too, and in no variable that its commands get."""
    await self.exec_as_agent(environment, f'words="$BOARD_TASK"; unset BOARD_TASK; furb begin main > /dev/null && printf %s "$words" | furb ask main - > /logs/agent/answer.txt', env={"BOARD_TASK": instruction, "FURB_HOME": HOME})

  def populate_context_post_run(self, context): pass  # the meter counts for all


class Pi(Shipped):
  def _build_custom_models_json(self, access, model_id):
    """What the board gives it since 9 November 2026 beside what Harbor does: the model sees images."""
    if all_ := super()._build_custom_models_json(access, model_id):
      for one in all_["providers"].values(): one["models"][0]["input"] = ["text", "image"]
    return all_
