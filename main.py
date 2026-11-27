from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from datetime import datetime

app = FastAPI()

machines = {}

@app.post("/api/update")
async def update(request: Request):
    data = await request.json()
    mid = data.get("id")
    if mid:
        machines[mid] = data
        machines[mid]["updated"] = datetime.now().isoformat()
    return {"ok": True}

@app.get("/api/status")
async def status():
    return machines

@app.get("/", response_class=HTMLResponse)
async def dashboard():
    return """
<!DOCTYPE html>
<html lang=\"it\">
<head>
<meta charset=\"UTF-8\">
<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">
<title>Monitor CNC</title>
<style>
body { font-family: system-ui, sans-serif; background:#111; color:#eee; margin:0; padding:12px; }
h1 { text-align:center; font-size:1.4rem; }
.grid { display:grid; grid-template-columns:repeat(auto-fit, minmax(280px, 1fr)); gap:12px; }
.card { background:#1e1e1e; border-radius:16px; padding:16px; cursor:pointer; }
.header { display:flex; justify-content:space-between; align-items:center; }
.name { font-size:1.2rem; font-weight:600; }
.light { width:42px; height:42px; border-radius:50%; }
.green { background:#00e676; }
.red { background:#ff1744; }
.blue { background:#2979ff; }
.yellow { background:#ffeb3b; }
.gray { background:#555; }
.detail { display:none; margin-top:12px; font-size:0.9rem; line-height:1.6; }
.card.open .detail { display:block; }
.big { font-size:1.4rem; font-weight:700; }
</style>
</head>
<body>
<h1>Monitor Macchine</h1>
<div class=\"grid\" id=\"app\"></div>
<script>
async function load() {
  const r = await fetch('/api/status');
  const data = await r.json();
  const app = document.getElementById('app');
  app.innerHTML = '';
  for (const [id, m] of Object.entries(data)) {
    const light = m.light || 'gray';
    const rem = m.remaining > 0 ? Math.round(m.remaining)+'s' : '\u2014';
    app.innerHTML += `
      <div class=\"card\" onclick=\"this.classList.toggle('open')\">
        <div class=\"header\">
          <div class=\"name\">${m.name}</div>
          <div class=\"light ${light}\"></div>
        </div>
        <div class=\"big\">Rimanente: ${rem}</div>
        <div>${m.program || '\u2014'}</div>
        <div class=\"detail\">
          <div>Tempo ciclo: ${m.cycle_time || 0}s</div>
          <div>Pezzi: ${m.part_count || 0}</div>
          <div>Utensile: ${m.tool || '\u2014'}</div>
          <div>Mandrino: ${m.spindle_speed || '\u2014'} rpm</div>
          <div>Avanzamento: ${m.feed_rate || '\u2014'}</div>
          <div>Override F: ${m.feed_override || '\u2014'}%</div>
          <div>Override S: ${m.spindle_override || '\u2014'}%</div>
          <div>Potenza: ${m.power || '\u2014'}</div>
          <div>Corrente: ${m.current || '\u2014'}</div>
          <div>Allarmi: ${m.alarms || 0}</div>
        </div>
      </div>
    `;
  }
}
load();
setInterval(load, 2000);
</script>
</body>
</html>
"""
