"""try_lent.py FURB ROOT: whether a bench with --lent asks by the logins of the machine that lends, in the real rooms, with the real `claude`, and with stand-ins of both hosts. It asks no model. One play trusts no lender, so nothing may reach a host there, and in the last the host leaves in the middle of each answer, which the meter has to count as a fault and never as a harness that left."""
import http.client, http.server, importlib.util, json, os, pathlib, socket, sys, tempfile, threading, uuid
spec = importlib.util.spec_from_file_location("bench", pathlib.Path(__file__).with_name("bench.py")); b = importlib.util.module_from_spec(spec); spec.loader.exec_module(b)
at = pathlib.Path(tempfile.mkdtemp(dir="/private/tmp")); came = []
class Host(http.server.BaseHTTPRequestHandler):
  protocol_version, cut = "HTTP/1.1", False
  def log_message(self, *_): pass
  def do_POST(self):
    raw = self.rfile.read(int(self.headers.get("Content-Length") or 0)); host = self.headers["Host"]; came.append((host, self.command, self.path, self.headers.get("Authorization") == ("Bearer real-claude" if "anthropic" in host else "Bearer real-openai"), "lead-nowhere" in str(self.headers), len(raw)))
    if host == "chatgpt.com": events = [("response.created", {"response": {"id": "r"}}), ("response.output_item.done", {"output_index": 0, "item": {"type": "message", "id": "m", "role": "assistant", "status": "completed", "content": [{"type": "output_text", "text": "ok", "annotations": []}]}}), ("response.completed", {"response": {"id": "r", "status": "completed", "output": [], "usage": {"input_tokens": 1, "output_tokens": 1, "total_tokens": 2}}})]
    elif "/v1/messages" in self.path and "count" not in self.path: events = [("message_start", {"message": {"id": "msg_" + uuid.uuid4().hex, "type": "message", "role": "assistant", "model": json.loads(raw)["model"], "content": [], "stop_reason": None, "stop_sequence": None, "usage": {"input_tokens": 1, "output_tokens": 1}}}), ("content_block_start", {"index": 0, "content_block": {"type": "text", "text": ""}}), ("content_block_delta", {"index": 0, "delta": {"type": "text_delta", "text": "print(1)"}}), ("content_block_stop", {"index": 0}), ("message_delta", {"delta": {"stop_reason": "end_turn", "stop_sequence": None}, "usage": {"output_tokens": 1}}), ("message_stop", {})]
    else: return self.send_error(404)
    self.send_response(200); self.send_header("Content-Type", "text/event-stream"); self.send_header("Transfer-Encoding", "chunked"); self.send_header("Connection", "close"); self.end_headers()
    for name, more in events[:-1] if Host.cut else events: data = f"event: {name}\ndata: {json.dumps({'type': name, **more})}\n\n".encode(); self.wfile.write(b"%x\r\n%b\r\n" % (len(data), data))
    if not Host.cut: self.wfile.write(b"0\r\n\r\n")
  do_GET = do_HEAD = do_POST
host = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Host); threading.Thread(target=host.serve_forever, daemon=True).start()
b.outside = lambda _: http.client.HTTPConnection("127.0.0.1", host.server_port, timeout=20)
(at / "real").write_text("real-claude"); (at / "nowhere").write_text("lead-nowhere"); (at / "login.json").write_text(json.dumps({"access": b.seeming(), "refresh": "", "expires": 4102444800000, "account": "bench"}))
b.given |= {"furb": os.path.realpath(sys.argv[1]), "root": os.path.realpath(sys.argv[2]), "token": str(at / "real"), "login": str(at / "login.json")}
signed = b.signed; b.signed = lambda: {**signed(), "Authorization": "Bearer real-openai"}
server = b.lender(0); threading.Thread(target=server.serve_forever, daemon=True).start(); b.given["lent"] = f"here:{server.server_port}"
def carried(_, port):
  """As the way of furb, which leads to another machine alone: a pair of sockets, whose other end closes as soon as the lender does."""
  ours, its = socket.socketpair(); far = socket.create_connection(("127.0.0.1", int(port))); ours.settimeout(60)
  def flow(a, b, last):
    try:
      while data := a.recv(65536): b.sendall(data)
    except OSError: pass
    for one in (a, b) if last else (): one.close()
  for way in ((its, far, False), (far, its, True)): threading.Thread(target=flow, args=way, daemon=True).start()
  return ours
b.carried = carried
b.SMOKED, b.CALLS, bad = 45, at / "calls.jsonl", []
if not b.online(threading.Event()): bad.append("the lender is not heard")
for name, model, pem, Host.cut in (("pi", "sonnet", True, False), ("furb", "sonnet", True, False), ("pi", "sol", True, False), ("furb", "sol", True, False), ("pi", "sonnet", False, False), ("pi", "sol", True, True)):
  b.given["model"] = model; port = b.served([name]); run = b.Run(name, "smoke", model, port); run.token = "lead-nowhere"; run.asked_after = lambda *_: {}; came.clear()
  play = run.runs
  def runs(words, said, most, play=play, run=run, pem=pem):
    if not pem: run.env.pop("NODE_EXTRA_CA_CERTS")
    return play(words, said, most)
  run.runs = runs
  try: run.play()
  except Exception as fault: print(name, model, "ended by", type(fault).__name__, str(fault)[:200])
  asked = [one for one in came if one[2].split("?")[0].endswith(("/messages", "/responses"))]; holds = bool(asked) and all(one[3] and not one[4] for one in asked) if pem else not came
  if model == "sol": rows = [row for row in b.lines(b.CALLS) if row["trial"] == run.id]; holds = holds and bool(rows) and all("left" not in row and ("error" in row) == Host.cut for row in rows) or print("its calls", rows[:2]) or False
  print("holds" if holds else "FAILS", name, model, "trusts" if pem else "trusts nobody", "cut" if Host.cut else "whole", sorted({one[:5] for one in came})); holds or bad.append((name, model, pem)) or print((run.kept / "said.txt").read_text(errors="replace")[-600:])
sys.exit(bool(bad))
