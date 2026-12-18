from flask import Flask, render_template_string, request
import secrets
import string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="it">
<head>
<meta name="google-site-verification" content="9E-tHQf-7fQOTyfReQkf-Q91TxX0O-G3NCVoy7RNNhU" />
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="description" content="Generatore gratuito di password sicure e casuali. Crea password ad alta sicurezza e verifica la loro robustezza.">
    <title>PassGen Pro - Generatore Password Sicure Online</title>
    <style>
        body { font-family: system-ui, -apple-system, sans-serif; background: #0f172a; color: #f8fafc; max-width: 680px; margin: 30px auto; padding: 20px; line-height: 1.6; }
        .card { background: #1e293b; padding: 25px; border-radius: 14px; box-shadow: 0 4px 20px rgba(0,0,0,0.4); margin-bottom: 25px; }
        h1 { color: #38bdf8; margin-top: 0; font-size: 1.7rem; }
        h2 { color: #38bdf8; font-size: 1.25rem; margin-top: 0; }
        label { display: block; margin: 12px 0 6px; font-weight: 500; }
        input[type="number"] { width: 85px; padding: 8px; border-radius: 6px; border: 1px solid #334155; background: #0f172a; color: #fff; font-size: 1rem; }
        .btn-main { margin-top: 15px; width: 100%; padding: 13px; background: #38bdf8; color: #0f172a; font-weight: bold; font-size: 1.05rem; border: none; border-radius: 8px; cursor: pointer; }
        .btn-main:hover { background: #7dd3fc; }
        .result-box { margin-top: 20px; background: #0f172a; padding: 15px; border-radius: 8px; border: 1px solid #38bdf8; }
        .pwd-text { font-family: monospace; font-size: 1.25rem; word-break: break-all; text-align: center; margin-bottom: 12px; color: #f8fafc; }
        .btn-copy { width: 100%; padding: 9px; background: #334155; color: #f8fafc; border: none; border-radius: 6px; cursor: pointer; font-weight: 600; }
        .btn-copy:hover { background: #475569; }
        .strength-bar { height: 8px; border-radius: 4px; margin-top: 12px; background: #334155; overflow: hidden; }
        .strength-fill { height: 100%; transition: width 0.3s; }
        .strength-label { font-size: 0.85rem; margin-top: 5px; text-align: right; font-weight: bold; }
        .promo-box { background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%); border: 1px solid #38bdf8; padding: 20px; border-radius: 12px; margin-bottom: 25px; text-align: center; }
        .promo-btn { display: inline-block; margin-top: 10px; padding: 10px 18px; background: #22c55e; color: #0f172a; font-weight: bold; text-decoration: none; border-radius: 8px; }
        .seo-guide { color: #cbd5e1; font-size: 0.95rem; }
        .seo-guide li { margin-bottom: 8px; }
        footer { text-align: center; color: #64748b; font-size: 0.8rem; margin-top: 30px; }
    </style>
</head>
<body>
    <div class="card">
        <h1>🔐 PassGen Pro</h1>
        <p>Genera password casuali crittograficamente sicure in un clic.</p>
        <form method="POST">
            <label>Lunghezza password (8 - 64 caratteri):</label>
            <input type="number" name="lunghezza" value="{{ lunghezza }}" min="8" max="64">
            <label><input type="checkbox" name="simboli" {% if simboli %}checked{% endif %}> Includi simboli speciali (!@#$%^&*)</label>
            <label><input type="checkbox" name="numeri" {% if numeri %}checked{% endif %}> Includi numeri (0-9)</label>
            <button type="submit" class="btn-main">⚡ Genera Password Sicura</button>
        </form>

        {% if password %}
        <div class="result-box">
            <div class="pwd-text" id="pwdText">{{ password }}</div>
            <button type="button" class="btn-copy" id="copyBtn" onclick="copiaPassword()">📋 Copia Password</button>
            <div class="strength-bar">
                <div class="strength-fill" style="width: {{ forza_perc }}%; background: {{ forza_colore }};"></div>
            </div>
            <div class="strength-label" style="color: {{ forza_colore }};">Sicurezza: {{ forza_testo }}</div>
        </div>
        {% endif %}
    </div>

    <!-- SPAZIO MONETIZZAZIONE (AFFILIAZIONE O BANNER) -->
    <div class="promo-box">
        <h2>🛡️ Proteggi tutte le tue password</h2>
        <p>Non salvarle su fogli di carta o nelle note del telefono. Usa un Password Manager cifrato per averle sempre al sicuro.</p>
        <!-- Sostituisci # con il tuo futuro link di affiliazione -->
        <a href="#consigliato" class="promo-btn">Scopri i migliori Password Manager →</a>
    </div>

    <!-- GUIDA SEO PER I MOTORI DI RICERCA -->
    <div class="card seo-guide">
        <h2>Come creare una password davvero sicura</h2>
        <p>Ogni giorno milioni di account vengono violati a causa di password troppo semplici o riutilizzate su più siti. Ecco le regole fondamentali per proteggerti:</p>
        <ul>
            <li><strong>Usa almeno 14-16 caratteri:</strong> La lunghezza è il fattore più importante contro gli attacchi automatizzati (brute-force).</li>
            <li><strong>Mescola lettere, numeri e simboli:</strong> Aumenta enormemente il numero di combinazioni possibili.</li>
            <li><strong>Mai riutilizzare la stessa password:</strong> Se un sito subisce una violazione, i malintenzionati proveranno quella stessa password sulla tua email e sui tuoi social.</li>
            <li><strong>Attiva l'autenticazione a due fattori (2FA):</strong> Aggiunge un secondo codice temporaneo oltre alla password.</li>
        </ul>
    </div>

    <footer>
        PassGen Pro - Le password vengono generate al momento e non vengono mai salvate.
    </footer>

    <script>
        function copiaPassword() {
            const testo = document.getElementById("pwdText").innerText;
            navigator.clipboard.writeText(testo).then(() => {
                const btn = document.getElementById("copyBtn");
                btn.innerText = "✅ Copiata negli appunti!";
                setTimeout(() => { btn.innerText = "📋 Copia Password"; }, 2000);
            });
        }
    </script>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def index():
    password = ""
    lunghezza = 16
    simboli = True
    numeri = True
    forza_perc = 0
    forza_colore = "#ef4444"
    forza_testo = "Debole"

    if request.method == "POST":
        lunghezza = max(8, min(64, int(request.form.get("lunghezza", 16))))
        simboli = "simboli" in request.form
        numeri = "numeri" in request.form

        caratteri = string.ascii_letters
        if numeri:
            caratteri += string.digits
        if simboli:
            caratteri += "!@#$%^&*()-_=+"

        password = "".join(secrets.choice(caratteri) for _ in range(lunghezza))

        punteggio = lunghezza * 4
        if numeri:
            punteggio += 15
        if simboli:
            punteggio += 20

        if punteggio < 55:
            forza_perc, forza_colore, forza_testo = 35, "#ef4444", "Debole"
        elif punteggio < 80:
            forza_perc, forza_colore, forza_testo = 65, "#f59e0b", "Media"
        elif punteggio < 105:
            forza_perc, forza_colore, forza_testo = 85, "#22c55e", "Forte"
        else:
            forza_perc, forza_colore, forza_testo = 100, "#38bdf8", "Molto Forte"

    return render_template_string(
        HTML,
        password=password,
        lunghezza=lunghezza,
        simboli=simboli,
        numeri=numeri,
        forza_perc=forza_perc,
        forza_colore=forza_colore,
        forza_testo=forza_testo
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
