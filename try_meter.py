"""A reply that its harness left ran on at the host for minutes, and all of it was billed. Plays the meter of board.py and kept.py behind the relay of a box, with a made up OpenRouter: uv run -q --no-project -p 3.14 try_meter.py"""
import http.client, http.server, json, pathlib, socket, tempfile, threading, time
import board, kept

wrote, asked, asks, turn = {}, [], [], {}
class Router(http.server.BaseHTTPRequestHandler):
  def log_message(self, *_): pass
  def do_GET(self):  # what a reply cost, which it knows at the second ask
    id = self.path.split("=")[1]; asked.append(id); known = turn["bills"] and asked.count(id) > 1
    data = json.dumps({"data": {"id": id, "total_cost": 0.25, "native_tokens_prompt": 900, "native_tokens_cached": 800, "native_tokens_completion": 7, "native_tokens_reasoning": 2}} if known else {"error": {"code": 404}}).encode()
    self.send_response(200 if known else 404); self.send_header("Content-Length", str(len(data))); self.end_headers(); self.wfile.write(data)
  def do_POST(self):
    self.rfile.read(int(self.headers["Content-Length"])); self.send_response(200); self.end_headers(); id = turn["id"]; wrote[id] = 0
    says = lambda **more: (self.wfile.write(b"data: " + json.dumps({"id": id, "provider": "Made up", "choices": [], **more}).encode() + b"\n\n"), self.wfile.flush())
    try:
      for _ in range(turn["pieces"]): says(choices=[{"delta": {"content": "x"}, "finish_reason": None}]); wrote[id] += 1; time.sleep(0.01)
      if turn["ends"]: says(choices=[{"delta": {}, "finish_reason": "stop"}]); says(usage={"prompt_tokens": 1000, "completion_tokens": 40, "cost": 0.5, "prompt_tokens_details": {"cached_tokens": 600}})
    except OSError: pass
    wrote[id] = wrote[id], "the host ended"

router = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Router); threading.Thread(target=router.serve_forever, daemon=True).start()
at = pathlib.Path(tempfile.mkdtemp(dir="/tmp")); board.ROUTER = f"http://127.0.0.1:{router.server_port}"; board.STORE = kept.STORE = at
board.Meter.way, board.Meter.bound, board.Meter.key, board.Meter.later = "furb", 9, "none", (0.1, 0.1, 0.1)
door = kept.Door(str(at / "meter"), kept.Meter); threading.Thread(target=door.serve_forever, daemon=True).start()
with socket.create_server(("127.0.0.1", 0)) as free: port = free.getsockname()[1]
threading.Thread(target=exec, args=(kept.CARRY.replace(str(kept.PORT), str(port)).replace("/door/meter", str(at / "meter")), {}), daemon=True).start(); time.sleep(0.5)

def ask(id, pieces, leaves=False, ends=True, bills=True):
  """The row of one reply, which its harness leaves behind the third piece or hears to its end."""
  turn.update(id=id, pieces=pieces, ends=ends, bills=bills); link = http.client.HTTPConnection("127.0.0.1", port, timeout=20)
  link.request("POST", "/one/v1/chat/completions", json.dumps({"messages": [{"role": "system", "content": "word " * 1000}]}), {"Content-Type": "application/json"}); answer = link.getresponse(); heard = []
  while (line := answer.readline()) and not (leaves and len(heard) > 4): heard.append(line)
  answer.close(); link.close(); until = time.monotonic() + 15; asks.append(id)
  while time.monotonic() < until:
    if len(rows := kept.lines(at / "calls.jsonl")) == len(asks): break
    time.sleep(0.02)
  else: raise AssertionError(f"{id}: the meter still hears a reply that nobody reads: {wrote[id]} pieces")
  while not isinstance(wrote[id], tuple) and time.monotonic() < until: time.sleep(0.02)
  return rows[-1]

one = ask("whole", 5); assert (one["input"], one["cached"], one["output"], one["billed"], one.get("cut"), asked) == (1000, 600, 40, 0.5, None, []), one
two = ask("cut", 100000, leaves=True); assert two["cut"] and not two.get("error") and (two["input"], two["cached"], two["output"], two["billed"]) == (900, 800, 7, 0.25) and asked == ["cut", "cut"], (two, asked)
assert wrote["cut"][0] < 300, f"the host wrote {wrote['cut'][0]} pieces for nobody"
three = ask("silent", 100000, leaves=True, bills=False); assert three["cut"] and three["reckoned"] and three["cached"] == 900 and three["input"] > 1200 and 3 <= three["output"] < 300 and three["usd"] > 0, three
four = ask("broken", 4, ends=False); assert not four.get("cut") and four["billed"] == 0.25, four
assert abs(board.Meter.spent - (0.5 + 0.25 + three["usd"] + 0.25)) < 1e-9 and not any(kept.Meter.flying.values()), board.Meter.spent
print("whole, cut, cut with no bill, and left by the host:", [(row["input"], row["cached"], row["output"], row.get("billed")) for row in (one, two, three, four)], "| the host wrote", wrote["cut"][0], "pieces of 100000")
