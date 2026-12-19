# ============================================================
# SHADOW GUEST GENERATOR API
# Domain: guest.freefireth.site
# Endpoint: GET /register?api_key=ShadowGMRFF&pass={guest_password}
# Response: {"uid": 8463036123}  ya  {"error": "..."}
# ============================================================

import os, json, time, hmac, hashlib, random
import requests, urllib3
from flask import Flask, request, jsonify, redirect, render_template_string

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

app = Flask(__name__)

# ---- CONFIG ----
API_KEY = "ShadowGMRFF"
GOP_URL    = "https://ffmconnect.live.gop.garenanow.com"
API_DOMAIN = "guest.freefireth.site"
cLiEnT_iD     = 100067
cLiEnT_sEcReT = "2ee44819e9b4598845141067b281621874d0d5d7af9d8f7e00c1e54715b7d1e3"
CLIENT_VERSION = "1.134.21"

# ---- UA ----
def random_msdk_ua(app_version=CLIENT_VERSION):
    devices = ["ASUS_AI2401_A","SM-G998B","CPH2095","Pixel 6","OnePlus 9 Pro",
               "Samsung Galaxy S23 Ultra","Xiaomi 13 Pro","Redmi Note 10 Pro",
               "Moto G100","OPPO Find X3","Vivo X60 Pro","Realme GT 5G",
               "sdk_gphone64_x86_64"]
    device  = random.choice(devices)
    version = random.choice(["9","10","11","12","13","17"])
    lang    = random.choice(["en","hi","id","th"])
    region  = random.choice(["US","IND","ID","TH"])
    return f"GarenaMSDK/4.0.44({device} ;Android {version};{lang};{region};app {app_version} 2019121269;)"

# ---- CORE: guest register with retry ----
def guest_register(password, max_attempts=8):
    url = f"{GOP_URL.rstrip('/')}/api/v2/oauth/guest:register"
    payload = {"app_id": cLiEnT_iD, "client_type": 2, "password": password, "source": 2}
    raw = json.dumps(payload, separators=(',', ':'))
    sig = hmac.new(cLiEnT_sEcReT.encode(), raw.encode(), hashlib.sha256).hexdigest()

    last_error = None
    for attempt in range(max_attempts):
        headers = {
            "User-Agent": random_msdk_ua(),
            "Authorization": f"Signature {sig}",
            "Accept": "application/json",
            "Content-Type": "application/json; charset=utf-8",
            "Connection": "Keep-Alive", "Accept-Encoding": "gzip",
        }
        try:
            r = requests.post(url, headers=headers, data=raw, timeout=20, verify=False)
            if r.status_code == 200:
                d = r.json()
                if d.get("code") == 0:
                    uid = d.get("data", {}).get("uid")
                    if uid:
                        return {"uid": uid}
                last_error = f"code={d.get('code')} error={d.get('error')}"
            else:
                last_error = f"HTTP {r.status_code}"
        except Exception as e:
            last_error = f"{type(e).__name__}: {e}"

        if "too_many" in str(last_error) or "429" in str(last_error):
            time.sleep(3.0 + attempt * 2.0)
        else:
            time.sleep(1.5 + attempt * 1.0)

    return {"error": last_error}

# ============================================================
# INDEX PAGE (professional dark UI)
# ============================================================
INDEX_HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Shadow Guest Generator API</title>
<link href="https://fonts.googleapis.com/css2?family=Orbitron:wght@600;800&family=Rajdhani:wght@400;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">
<style>
  * { margin:0; padding:0; box-sizing:border-box; }
  html, body { height:100%; }
  body {
    font-family:'Rajdhani', sans-serif;
    background:#05060a;
    color:#e8ecf3;
    min-height:100vh;
    display:flex; align-items:center; justify-content:center;
    padding:30px 20px;
    overflow-x:hidden;
    position:relative;
  }
  /* animated background */
  body::before {
    content:"";
    position:fixed; inset:0;
    background:
      radial-gradient(circle at 20% 20%, rgba(0,229,255,0.18), transparent 40%),
      radial-gradient(circle at 80% 80%, rgba(168,85,247,0.18), transparent 40%),
      radial-gradient(circle at 50% 50%, rgba(34,197,94,0.10), transparent 60%);
    z-index:-2;
    animation:bgPulse 8s ease-in-out infinite alternate;
  }
  body::after {
    content:"";
    position:fixed; inset:0;
    background-image:
      linear-gradient(rgba(255,255,255,0.03) 1px, transparent 1px),
      linear-gradient(90deg, rgba(255,255,255,0.03) 1px, transparent 1px);
    background-size:50px 50px;
    z-index:-1;
    mask-image:radial-gradient(circle at center, black 30%, transparent 80%);
  }
  @keyframes bgPulse {
    0%   { transform:scale(1);   opacity:1; }
    100% { transform:scale(1.15); opacity:0.8; }
  }

  .card {
    width:100%; max-width:820px;
    background:rgba(15,18,28,0.75);
    backdrop-filter:blur(18px);
    -webkit-backdrop-filter:blur(18px);
    border:1px solid rgba(0,229,255,0.25);
    border-radius:22px;
    padding:48px 40px;
    box-shadow:
      0 0 0 1px rgba(255,255,255,0.03) inset,
      0 25px 60px rgba(0,0,0,0.6),
      0 0 80px rgba(0,229,255,0.08);
    position:relative;
    animation:fadeUp 0.9s ease both;
  }
  @keyframes fadeUp {
    from { opacity:0; transform:translateY(30px); }
    to   { opacity:1; transform:translateY(0); }
  }
  .card::before {
    content:"";
    position:absolute; inset:-1px;
    border-radius:22px;
    padding:1px;
    background:linear-gradient(135deg, #00e5ff, #a855f7, #22c55e, #00e5ff);
    background-size:300% 300%;
    -webkit-mask:linear-gradient(#000 0 0) content-box, linear-gradient(#000 0 0);
    -webkit-mask-composite:xor;
            mask-composite:exclude;
    animation:borderFlow 6s linear infinite;
    pointer-events:none;
  }
  @keyframes borderFlow {
    0%   { background-position:0% 50%; }
    100% { background-position:300% 50%; }
  }

  .logo {
    display:flex; align-items:center; justify-content:center; gap:14px;
    margin-bottom:8px;
  }
  .logo i {
    font-size:34px;
    background:linear-gradient(135deg,#00e5ff,#a855f7);
    -webkit-background-clip:text;
    -webkit-text-fill-color:transparent;
    filter:drop-shadow(0 0 10px rgba(0,229,255,0.6));
  }
  h1 {
    font-family:'Orbitron', sans-serif;
    font-size:32px;
    font-weight:800;
    text-align:center;
    letter-spacing:1.5px;
    background:linear-gradient(90deg,#00e5ff,#a855f7,#22c55e);
    background-size:200% auto;
    -webkit-background-clip:text;
    -webkit-text-fill-color:transparent;
    animation:shine 4s linear infinite;
  }
  @keyframes shine {
    to { background-position:200% center; }
  }
  .subtitle {
    text-align:center;
    color:#8b95a7;
    font-size:15px;
    letter-spacing:2px;
    text-transform:uppercase;
    margin-bottom:6px;
  }
  .domain {
    text-align:center;
    margin-bottom:30px;
  }
  .domain span {
    display:inline-block;
    padding:6px 16px;
    border-radius:30px;
    background:rgba(0,229,255,0.08);
    border:1px solid rgba(0,229,255,0.3);
    color:#00e5ff;
    font-family:'Orbitron', sans-serif;
    font-size:12px;
    letter-spacing:1.5px;
  }
  .status {
    display:flex; justify-content:center; align-items:center; gap:8px;
    margin-bottom:34px;
    font-size:13px; color:#22c55e;
    letter-spacing:1px; text-transform:uppercase;
  }
  .dot {
    width:8px; height:8px; border-radius:50%;
    background:#22c55e;
    box-shadow:0 0 10px #22c55e;
    animation:pulse 1.6s infinite;
  }
  @keyframes pulse {
    0%,100% { opacity:1; transform:scale(1); }
    50%     { opacity:0.4; transform:scale(1.3); }
  }

  .section-title {
    font-family:'Orbitron', sans-serif;
    font-size:13px;
    letter-spacing:3px;
    text-transform:uppercase;
    color:#8b95a7;
    text-align:center;
    margin-bottom:18px;
  }

  .links {
    display:grid;
    grid-template-columns:repeat(2, 1fr);
    gap:14px;
    margin-bottom:26px;
  }
  .btn {
    display:flex; align-items:center; gap:14px;
    padding:16px 20px;
    border-radius:14px;
    text-decoration:none;
    color:#e8ecf3;
    font-weight:600;
    font-size:15px;
    letter-spacing:0.5px;
    border:1px solid rgba(255,255,255,0.08);
    background:rgba(255,255,255,0.02);
    transition:all 0.3s ease;
    position:relative;
    overflow:hidden;
  }
  .btn i {
    font-size:20px;
    width:24px; text-align:center;
    transition:transform 0.3s ease;
  }
  .btn .label {
    display:flex; flex-direction:column; line-height:1.2;
  }
  .btn .label small {
    font-size:11px;
    color:#8b95a7;
    font-weight:400;
    letter-spacing:0.5px;
    text-transform:uppercase;
  }
  .btn:hover {
    transform:translateY(-3px);
    border-color:rgba(0,229,255,0.4);
    box-shadow:0 10px 30px rgba(0,229,255,0.15);
  }
  .btn:hover i { transform:scale(1.15) rotate(-8deg); }
  .btn::after {
    content:"";
    position:absolute; top:0; left:-100%;
    width:100%; height:100%;
    background:linear-gradient(90deg, transparent, rgba(255,255,255,0.08), transparent);
    transition:left 0.6s ease;
  }
  .btn:hover::after { left:100%; }

  .btn.telegram i { color:#29b6f6; }
  .btn.instagram i { color:#e1306c; }
  .btn.channel i  { color:#a855f7; }
  .btn.youtube i  { color:#ff0000; }

  .btn.telegram:hover { border-color:rgba(41,182,246,0.5);  box-shadow:0 10px 30px rgba(41,182,246,0.2); }
  .btn.instagram:hover{ border-color:rgba(225,48,108,0.5);  box-shadow:0 10px 30px rgba(225,48,108,0.2); }
  .btn.channel:hover  { border-color:rgba(168,85,247,0.5);  box-shadow:0 10px 30px rgba(168,85,247,0.2); }
  .btn.youtube:hover  { border-color:rgba(255,0,0,0.5);     box-shadow:0 10px 30px rgba(255,0,0,0.2); }

  .endpoint {
    margin-top:10px;
    padding:18px 20px;
    border-radius:14px;
    background:rgba(0,0,0,0.4);
    border:1px dashed rgba(0,229,255,0.3);
    font-family:'Consolas', monospace;
    font-size:13px;
    word-break:break-all;
    color:#8b95a7;
  }
  .endpoint .label {
    font-family:'Orbitron', sans-serif;
    font-size:11px;
    letter-spacing:2px;
    color:#00e5ff;
    display:block;
    margin-bottom:8px;
    text-transform:uppercase;
  }
  .endpoint code {
    color:#22c55e;
  }

  footer {
    text-align:center;
    margin-top:30px;
    font-size:12px;
    color:#555e6f;
    letter-spacing:1px;
  }
  footer b { color:#00e5ff; }

  @media (max-width:640px) {
    .card { padding:34px 22px; }
    h1 { font-size:24px; }
    .links { grid-template-columns:1fr; }
    .logo i { font-size:26px; }
  }
</style>
</head>
<body>
  <div class="card">
    <div class="logo">
      <i class="fa-solid fa-ghost"></i>
      <h1>SHADOW GUEST GENERATOR</h1>
    </div>
    <div class="subtitle">API Server</div>
    <div class="domain"><span>guest.freefireth.site</span></div>

    <div class="status">
      <span class="dot"></span> API Online &amp; Operational
    </div>

    <div class="section-title">✦ Connect With Us ✦</div>

    <div class="links">
      <a class="btn telegram" href="https://t.me/ShadowGMRFF" target="_blank" rel="noopener">
        <i class="fa-brands fa-telegram"></i>
        <span class="label">Telegram Profile<small>@ShadowGMRFF</small></span>
      </a>
      <a class="btn instagram" href="https://instagram.com/ShadowGamerzSF" target="_blank" rel="noopener">
        <i class="fa-brands fa-instagram"></i>
        <span class="label">Instagram<small>@ShadowGamerzSF</small></span>
      </a>
      <a class="btn channel" href="https://t.me/ShadowGamerzOfficial" target="_blank" rel="noopener">
        <i class="fa-solid fa-bullhorn"></i>
        <span class="label">Telegram Channel<small>@ShadowGamerzOfficial</small></span>
      </a>
      <a class="btn youtube" href="https://youtube.com/@TheShadowGamerFF" target="_blank" rel="noopener">
        <i class="fa-brands fa-youtube"></i>
        <span class="label">YouTube<small>@TheShadowGamerFF</small></span>
      </a>
    </div>

    <div class="endpoint">
      <span class="label">API Endpoint</span>
      GET <code>/register?api_key=YOUR_KEY&amp;pass=YOUR_PASSWORD</code>
    </div>

    <footer>
      © 2026 <b>Shadow Gamerz</b> — All Rights Reserved
    </footer>
  </div>
</body>
</html>
"""

# ============================================================
# ROUTES
# ============================================================
@app.route("/", methods=["GET"])
def index():
    return render_template_string(INDEX_HTML), 200

@app.route("/register", methods=["GET"])
def register():
    api_key = request.args.get("api_key")
    if api_key != API_KEY:
        return jsonify({"error": "unauthorized"}), 401

    password = request.args.get("pass")
    if not password:
        return jsonify({"error": "pass required"}), 400

    result = guest_register(password)

    if "uid" in result:
        return jsonify({"uid": result["uid"]}), 200
    else:
        return jsonify(result), 429

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "service": "shadow-guest-api"}), 200

# ============================================================
# CATCH-ALL: koi bhi unknown route → / pe redirect
# ============================================================
@app.route("/<path:anypath>", methods=["GET", "POST", "PUT", "DELETE", "PATCH", "OPTIONS"])
@app.route("/favicon.ico", methods=["GET"])
def catch_all(anypath=None):
    return redirect("/", code=302)

# ============================================================
# RUN
# ============================================================
if __name__ == "__main__":
    print(f"🚀 Shadow Guest Generator API")
    print(f"🌐 Index    : http://localhost:5000/")
    print(f"🔗 Endpoint : http://localhost:5000/register?api_key={API_KEY}&pass=TESTPASS123")
    app.run(host="0.0.0.0", port=5000, threaded=True)
