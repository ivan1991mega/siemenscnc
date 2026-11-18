# Backend FastAPI per Railway
# requirements.txt: fastapi uvicorn

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from datetime import datetime
import json

app = FastAPI()

# Stato in memoria delle 3 macchine
machines = {
    "macchina1": {"name": "Macchina 1", "light": "gray", "remaining": 0, "cycle_time": 0, "program": "—", "status": "offline", "part_count": 0, "alarms": 0, "updated": None},
    "macchina2": {"name": "Macchina 2", "light": "gray", "remaining": 0, "cycle_time": 0, "program": "—", "status": "offline", "part_count": 0, "alarms": 0, "updated": None},
    "macchina3": {"name": "Macchina 3", "light": "gray", "remaining": 0, "cycle_time": 0, "program": "—", "status": "offline", "part_count": 0, "alarms": 0, "updated": None},
}

@app.post("/api/update")
async def update(request: Request):
    data = await request.json()
    mid = data.get("id")
    if mid in machines:
        machines[mid].update({
            "name": data.get("name", machines[mid]["name"]),
            "light": data.get("light", "gray"),
            "remaining": data.get("remaining", 0),
            "cycle_time": data.get("cycle_time", 0),
            "program": data.get("program", "—"),
            "status": data.get("status", "unknown"),
            "part_count": data.get("part_count", 0),
            "alarms": data.get("alarms", 0),
            "updated": datetime.now().isoformat()
        })
    return {"ok": True}

@app.get("/api/status")
async def status():
    return machines

@app.get("/", response_class=HTMLResponse)
async def dashboard():
    return """
<!DOCTYPE html>
<html lang="it">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1">
<title>Monitor CNC</title>
<style>
  body { font-family: system-ui, -apple-system, sans-serif; background:#111; color:#eee; margin:0; padding:12px; }
  h1 { text-align:center; font-size:1.4rem; margin:10px 0 20px; }
  .card { background:#1e1e1e; border-radius:16px; padding:16px; margin-bottom:14px; box-shadow:0 4px 12px rgba(0,0,0,.4); }
  .header { display:flex; justify-content:space-between; align-items:center; }
  .name { font-size:1.2rem; font-weight:600; }
  .light { width:42px; height:42px; border-radius:50%; box-shadow:0 0 12px currentColor; }
  .green { background:#00e676; color:#00e676; }
  .red { background:#ff1744; color:#ff1744; }
  .blue { background:#2979ff; color:#2979ff; }
  .gray { background:#555; color:#555; }
  .info { margin-top:10px; font-size:0.95rem; line-height:1.5; }
  .big { font-size:1.6rem; font-weight:700; color:#fff; }
  .prog { color:#aaa; font-size:0.85rem; }
  .time { color:#bbb; font-size:0.75rem; text-align:right; margin-top:8px; }
</style>
</head>
<body>
<h1>Monitor Macchine CNC</h1>
<div id="app"></div>
<script>
async function load() {
  try {
    const r = await fetch('/api/status');
    const data = await r.json();
    const app = document.getElementById('app');
    app.innerHTML = '';
    for (const [id, m] of Object.entries(data)) {
      const lightClass = m.light || 'gray';
      const remaining = m.remaining > 0 ? Math.round(m.remaining) + 's' : '—';
      app.innerHTML += `
        <div class="card">
          <div class="header">
            <div class="name">${m.name}</div>
            <div class="light ${lightClass}"></div>
          </div>
          <div class="info">
            <div class="big">Rimanente: ${remaining}</div>
            <div>Tempo ciclo: ${m.cycle_time}s</div>
            <div class="prog">${m.program}</div>
            <div>Pezzi: ${m.part_count} | Allarmi: ${m.alarms}</div>
          </div>
          <div class="time">Aggiornato: ${m.updated ? new Date(m.updated).toLocaleTimeString() : '—'}</div>
        </div>
      `;
    }
  } catch(e) { console.error(e); }
}
load();
setInterval(load, 2000);
</script>
</body>
</html>
"""
