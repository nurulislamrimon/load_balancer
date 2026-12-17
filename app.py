import socket
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

NAME = socket.gethostname()

PAGE = f"""<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>Load balancer test</title>
<style>
  body {{ font: 18px system-ui; max-width: 36rem; margin: 3rem auto; padding: 0 1rem }}
  button {{ font: inherit; padding: .5rem 1rem }}
  label {{ display: block; margin: 1rem 0 }}
  meter {{ width: 100%; height: 2rem }}
</style>
<h1>This page came from {NAME}</h1>
<p>Refresh to see another instance answer, or send a batch:</p>
<button>Send 30 requests</button>
<p id="status" role="status"></p>
<div id="results"></div>
<script>
const button = document.querySelector("button"), status = document.querySelector("#status");
button.onclick = async () => {{
  button.disabled = true;
  const counts = {{}};
  let failed = 0;
  for (let i = 1; i <= 30; i++) {{
    try {{
      const r = await fetch("/whoami", {{cache: "no-store"}});
      if (!r.ok) throw new Error(r.status);
      const name = await r.text();
      counts[name] = (counts[name] || 0) + 1;
    }} catch {{ failed++; }}
    status.textContent = `${{i}} sent, ${{failed}} failed`;
    document.querySelector("#results").innerHTML = Object.keys(counts).sort().map(n =>
      `<label>${{n}}: ${{counts[n]}} requests<meter max="30" value="${{counts[n]}}"></meter></label>`).join("");
  }}
  button.disabled = false;
}};
</script>
</html>"""


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        routes = {"/": ("text/html", PAGE), "/whoami": ("text/plain", NAME)}
        if self.path not in routes:
            return self.send_error(404)
        kind, text = routes[self.path]
        body = text.encode()
        self.send_response(200)
        self.send_header("Content-Type", f"{kind}; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)


ThreadingHTTPServer(("", 8000), Handler).serve_forever()
