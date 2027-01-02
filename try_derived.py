"""Holds `derived` of bench.py against calls whose count the meter knows, and plays calls that are cut through the meter with a made up ChatGPT. It asks no model: uv run -q --no-project -p 3.14 --with tiktoken try_derived.py"""
import collections, glob, gzip, importlib.util, io, json, os, re, sys
here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("bench", here + "/bench.py"); b = importlib.util.module_from_spec(spec); spec.loader.exec_module(b)
off, cache, cuts, left = collections.defaultdict(list), [], 0, collections.Counter()
calls = collections.defaultdict(list)
for c in b.lines(b.CALLS):
  if c.get("status") == 200: calls[c["trial"]].append(c)
for run, its in sorted(calls.items()):
  path = b.STORE / "bodies" / run / "last.json.gz"; counts = [c.get("asked", {}).get("items", 0) for c in its]
  if "smoke" in run or not path.exists() or not re.match("(furb|pi)-.*-sol", run) or counts != sorted(counts): continue  # only the last request is kept, and it holds the earlier ones of one session alone
  items, past, behind = json.loads(gzip.open(path).read())["input"], [], False; replies = 0
  ours = lambda one: one.get("role") == "assistant" or one.get("type") in ("reasoning", "function_call", "custom_tool_call")
  for c in its:
    body = {"input": items[:c["asked"]["items"]]}; known = c.get("input") and not c.get("derived")
    replies, had = sum(ours(one) and not (at and ours(items[at - 1])) for at, one in enumerate(body["input"])), replies; lost = replies > had + 1  # a second reply stands there whose call the meter never noted, so what it had thought is missing
    if past:
      whole, read = b.derived(body, past)
      if not known: cuts += 1
      elif behind or lost: left["behind a cut call, whose thoughts nobody counts" if behind else "behind a call that the meter lost"] += 1
      else: off[run.split("-")[0]].append(whole - c["input"]); cache.append(read - c["cached"])
    behind = not known
    if c.get("input") or past: past.append((body["input"], c.get("input") or whole, c.get("thought") or 0))
for name, its in off.items(): print(name, len(its), "known calls, off by", min(its), "to", max(its), "tokens")
if off: print("the cache is off by", min(cache), "to", max(cache), "in", len(cache), "|", cuts, "calls were cut | left out:", dict(left))
else: print("this store holds no known call, so the meter alone is played")
assert all(-400 < n < 400 for its in off.values() for n in its)

# The meter itself
b.words = []  # as the program binds it once it runs as a script: that hid a function of this name, and a round lost each cut call
class Answer:
  status = 200
  def __init__(self, events): self.events = events
  def __iter__(self): return iter([b"data: " + json.dumps(e).encode() + b"\n" for e in self.events])
class Up:
  turn = []
  def __init__(self, *_, **__): pass
  def request(self, *_): pass
  def getresponse(self): return Answer(Up.turn.pop(0))
  def close(self): pass
class Pipe(io.BytesIO):
  most = 10 ** 9
  def write(self, data):
    Pipe.most -= 1
    if Pipe.most < 0: raise BrokenPipeError
    return len(data)
b.http.client.HTTPSConnection = Up; b.signed = lambda: {}; b.given.update(model="sol", lent=""); noted = []; b.note = lambda path, row: noted.append(row)
import pathlib, tempfile; b.STORE = pathlib.Path(tempfile.mkdtemp())
meter = object.__new__(b.Meter); meter.wfile = Pipe(); meter.send_response = meter.send_header = lambda *_: None; meter.end_headers = lambda: None
item = lambda role, text: {"id": "msg_" + str(len(text)), "role": role, "content": [{"type": "input_text", "text": text}]}
says = lambda *texts: [{"type": "response.output_text.delta", "delta": text} for text in texts]
ends = lambda i, c, o, t: [{"type": "response.completed", "response": {"id": "r", "usage": {"input_tokens": i, "input_tokens_details": {"cached_tokens": c}, "output_tokens": o, "output_tokens_details": {"reasoning_tokens": t}}}}]
def ask(items, events, most=10 ** 9): Up.turn, Pipe.most = [events], most; meter.ask({"input": items}, {"trial": "furb-x-sol1", "t": 1.0}); return noted[-1]
one = [item("system", "Do the task. " * 300)]; two = [*one, item("assistant", "ok"), item("user", "more " * 500)]; three = [*two, item("assistant", "yes"), item("user", "less " * 200)]
a = ask(one, says("ok") + ends(1000, 0, 40, 30)); assert (a["input"], a["output"], a.get("derived")) == (1000, 40, None), a
c = ask(two, says("word " * 50, "word " * 50, "word " * 50), 2); assert c["derived"] and c["left"] and c["cached"] == 989 and 1520 < c["input"] < 1550 and 90 < c["output"] < 160 and c["usd"] > 0, c
d = ask(three, says("half")); assert d["derived"] and "cut before its end" in d["error"] and d["cached"] == c["input"] - 11 and d["input"] > c["input"] + 200, d
e = ask([item("user", "An agent of its own. " * 50)], says("x"), 1); assert e["derived"] and e["cached"] == 0 and e["input"] > 100, e
print("the meter derives a call that its harness left, one that broke off, and the first of an agent:", [(x["input"], x["cached"], x["output"], x["usd"]) for x in (c, d, e)])

