from flask import Flask, render_template_string, request
import secrets
import string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="it">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>PassGen Pro - Generatore Password Sicure</title>
    <style>
        body { font-family: system-ui, sans-serif; background: #0f172a; color: #f8fafc; max-width: 600px; margin: 30px auto; padding: 20px; }
        .card { background: #1e293b; padding: 25px; border-radius: 12px; box-shadow: 0 4px 15px rgba(0,0,0,0.3); }
        h1 { color: #38bdf8; margin-top: 0; font-size: 1.6rem; }
        label { display: block; margin: 12px 0 6px; }
        input[type="number"] { width: 80px; padding: 8px; border-radius: 6px; border: none; font-size: 1rem; }
        button { margin-top: 15px; width: 100%; padding: 12px; background: #38bdf8; color: #0f172a; font-weight: bold; font-size: 1rem; border: none; border-radius: 8px; cursor: pointer; }
        .result { margin-top: 20px; background: #0f172a; padding: 15px; border-radius: 8px; font-family: monospace; font-size: 1.2rem; word-break: break-all; border: 1px solid #38bdf8; text-align: center; }
        .ad-space { margin-top: 25px; padding: 15px; border: 1px dashed #64748b; text-align: center; color: #94a3b8; font-size: 0.85rem; border-radius: 8px; }
    </style>
</head>
<body>
    <div class="card">
        <h1>🔐 Generatore Password Sicure</h1>
        <p>Crea password casuali ad alta sicurezza in un clic.</p>
        <form method="POST">
            <label>Lunghezza password (8 - 64 caratteri):</label>
            <input type="number" name="lunghezza" value="{{ lunghezza }}" min="8" max="64">
            <label><input type="checkbox" name="simboli" {% if simboli %}checked{% endif %}> Includi simboli speciali (!@#$%)</label>
            <button type="submit">Genera Nuova Password</button>
        </form>
        {% if password %}
        <div class="result">{{ password }}</div>
        {% endif %}
        <div class="ad-space">
            [Qui andrà il tuo futuro banner pubblicitario o link affiliato per Password Manager]
        </div>
    </div>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def index():
    password = ""
    lunghezza = 16
    simboli = True
    if request.method == "POST":
        lunghezza = int(request.form.get("lunghezza", 16))
        simboli = "simboli" in request.form
        caratteri = string.ascii_letters + string.digits
        if simboli:
            caratteri += "!@#$%^&*()-_=+"
        password = "".join(secrets.choice(caratteri) for _ in range(lunghezza))
    return render_template_string(HTML, password=password, lunghezza=lunghezza, simboli=simboli)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
