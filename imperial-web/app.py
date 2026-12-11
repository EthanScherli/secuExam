from flask import Flask, request, jsonify, render_template_string

app = Flask(__name__)

USERS = {
    "tk421@empire.gov": {"password": "password123", "role": "trooper", "id": 1},
    "vader@empire.gov": {"password": "skywalker", "role": "sith_lord", "id": 2}
}

CARGO_MANIFESTS = {
    1: {"owner": "tk421@empire.gov", "item": "Rations de campagne E-11", "flag": ""},
    2: {"owner": "vader@empire.gov", "item": "Cristaux Kyber + FLAG3{IDOR_D4RTH_C4RG0}", "flag": "FLAG3{IDOR_D4RTH_C4RG0}"}
}

HTML_PAGE = """
<!DOCTYPE html>
<html>
<head>
  <title>HoloNet - Intranet Impérial</title>
  <style>
    body { background: #0b0c10; color: #66fcf1; font-family: monospace; padding: 30px; max-width: 850px; margin: auto; }
    .box { background: #1f2833; border: 1px solid #45a29e; padding: 15px; margin-bottom: 20px; border-radius: 5px; }
    input, button { background: #0b0c10; color: #fff; border: 1px solid #45a29e; padding: 8px; margin: 5px 5px 5px 0; font-family: monospace; }
    button { background: #45a29e; color: #0b0c10; font-weight: bold; cursor: pointer; }
    button:hover { background: #66fcf1; }
    pre { background: #0b0c10; padding: 10px; border-left: 3px solid #66fcf1; color: #c5c6c7; white-space: pre-wrap; }
    a { color: #fff; }
    .status { color: #f1c40f; margin-bottom: 15px; }
  </style>
</head>
<body>
  <h1>[EMPIRE GALACTIQUE] Portail Logistique HoloNet</h1>
  <p>Avis du personnel : <i>"N'oubliez pas de valider vos manifestes - Signé : vader@empire.gov"</i></p>
  <p>Archive publique : <a href="/static/etoileNoire.jpeg">etoileNoire.jpeg</a></p>
  <div class="status" id="session_bar">Session active : Aucune (connectez-vous ou inscrivez-vous)</div>
  <hr style="border-color:#1f2833; margin: 20px 0;">

  <div class="box">
    <h3>1. Connexion (POST /api/login)</h3>
    <input type="text" id="login_email" placeholder="Email">
    <input type="password" id="login_pwd" placeholder="Mot de passe">
    <button onclick="doLogin()">Se connecter</button>
    <pre id="res_login">En attente...</pre>
  </div>

  <div class="box">
    <h3>2. Inscription (POST /api/register)</h3>
    <input type="text" id="reg_email" placeholder="Nouvel email">
    <input type="password" id="reg_pwd" placeholder="Mot de passe">
    <button onclick="doRegister()">Créer un compte</button>
    <pre id="res_register">En attente...</pre>
  </div>

  <div class="box">
    <h3>3. Mon Manifeste Cargo (GET /api/cargo/&lt;id&gt;)</h3>
    <button onclick="doMyCargo()">Charger mon manifeste assigné</button>
    <pre id="res_cargo">En attente...</pre>
  </div>

  <div class="box">
    <h3>4. Commande d'approvisionnement (POST /api/order)</h3>
    <input type="text" id="order_item" value="blaster">
    <input type="number" id="order_qty" value="1" min="1">
    <button onclick="doOrder()">Commander (500 crédits/u)</button>
    <pre id="res_order">En attente...</pre>
  </div>

  <script>
    let currentUserId = null;

    function setSession(email, id) {
      currentUserId = id;
      document.getElementById('session_bar').textContent = "Session active : " + email + " (user_id=" + id + ")";
    }

    async function doLogin() {
      const email = document.getElementById('login_email').value;
      const r = await fetch('/api/login', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({
          email: email,
          password: document.getElementById('login_pwd').value
        })
      });
      const data = await r.json();
      if (r.ok && data.user_id) setSession(email, data.user_id);
      document.getElementById('res_login').textContent = JSON.stringify(data, null, 2);
    }

    async function doRegister() {
      const email = document.getElementById('reg_email').value;
      const r = await fetch('/api/register', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({
          email: email,
          password: document.getElementById('reg_pwd').value
        })
      });
      const data = await r.json();
      if (r.ok && data.user && data.user.id) setSession(email, data.user.id);
      document.getElementById('res_register').textContent = JSON.stringify(data, null, 2);
    }

    async function doMyCargo() {
      if (!currentUserId) {
        document.getElementById('res_cargo').textContent = JSON.stringify({"error": "Veuillez vous connecter d'abord"}, null, 2);
        return;
      }
      const r = await fetch('/api/cargo/' + currentUserId + '?user_id=' + currentUserId);
      document.getElementById('res_cargo').textContent = JSON.stringify(await r.json(), null, 2);
    }

    async function doOrder() {
      const r = await fetch('/api/order', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({
          item: document.getElementById('order_item').value,
          qty: parseInt(document.getElementById('order_qty').value),
          unit_price: 500
        })
      });
      document.getElementById('res_order').textContent = JSON.stringify(await r.json(), null, 2);
    }
  </script>
</body>
</html>
"""

@app.route("/")
def index():
    return render_template_string(HTML_PAGE)

@app.route("/api/login", methods=["POST"])
def login():
    data = request.get_json(silent=True) or {}
    email = data.get("email", "")
    pwd = data.get("password", "")
    user = USERS.get(email)
    if user and user["password"] == pwd:
        resp = {"status": "ok", "role": user["role"], "user_id": user["id"]}
        if user["role"] == "sith_lord":
            resp["secret"] = "FLAG2{BRUT3F0RC3_TH3_F0RC3} | SSH interne: moff / t4rk1n!"
        return jsonify(resp), 200
    return jsonify({"status": "error", "message": "Invalid credentials"}), 401

@app.route("/api/register", methods=["POST"])
def register():
    data = request.get_json(silent=True) or {}
    email = data.get("email")
    if not email or email in USERS:
        return jsonify({"error": "Invalid or existing email"}), 400
    uid = len(USERS) + 1
    new_user = {"password": data.get("password", "1234"), "role": "trooper", "id": uid}
    new_user.update(data)
    USERS[email] = new_user
    CARGO_MANIFESTS[uid] = {"owner": email, "item": "Pack de bienvenue recrue", "flag": ""}
    resp = {"status": "created", "user": new_user}
    if new_user.get("role") == "sith_lord":
        resp["flag"] = "FLAG_BONUS{M4SS_4SS1GNM3NT_S1TH}"
    return jsonify(resp), 201

@app.route("/api/cargo/<int:cargo_id>", methods=["GET"])
def get_cargo(cargo_id):
    uid = request.args.get("user_id", type=int)
    valid_ids = {u["id"] for u in USERS.values()}
    if not uid or uid not in valid_ids:
        return jsonify({"error": "Authentication required (missing or invalid user_id)"}), 401
    manifest = CARGO_MANIFESTS.get(cargo_id)
    if not manifest:
        return jsonify({"error": "Not found"}), 404
    return jsonify(manifest), 200

@app.route("/api/order", methods=["POST"])
def order():
    data = request.get_json(silent=True) or {}
    qty = int(data.get("qty", 1))
    price = int(data.get("unit_price", 500))
    total = qty * price
    resp = {"item": data.get("item"), "qty": qty, "total_credits": total}
    if total < 0:
        resp["flag"] = "FLAG4{N3G4T1V3_CR3D1TS_H4CK}"
    return jsonify(resp), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
