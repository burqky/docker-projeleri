from flask import Flask, render_template_string, request, redirect
import os
import redis

app = Flask(__name__)

r = redis.Redis(
    host=os.environ.get("REDIS_HOST", "redis"),
    port=6379,
    decode_responses=True
)

HTML = """
<!DOCTYPE html>
<html lang="tr">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Docker Not Panosu</title>
  <style>
    body { background: #0f172a; color: #e2e8f0; font-family: system-ui, sans-serif; max-width: 600px; margin: 40px auto; padding: 20px; }
    .card { background: #1e293b; padding: 20px; border-radius: 12px; margin-bottom: 20px; border: 1px solid #334155; }
    h1 { margin-top: 0; color: #38bdf8; }
    .badge { display: inline-block; background: #0284c7; color: #fff; padding: 4px 12px; border-radius: 999px; font-size: 14px; }
    form { display: flex; gap: 10px; margin-top: 15px; }
    input { flex: 1; padding: 10px; border-radius: 8px; border: 1px solid #475569; background: #0f172a; color: #fff; }
    button { padding: 10px 18px; border: none; border-radius: 8px; background: #38bdf8; color: #0f172a; font-weight: bold; cursor: pointer; }
    ul { list-style: none; padding: 0; }
    li { background: #0f172a; padding: 12px; border-radius: 8px; margin-bottom: 8px; border-left: 3px solid #38bdf8; }
  </style>
</head>
<body>
  <div class="card">
    <h1>Docker Not Panosu</h1>
    <p>Toplam Ziyaret: <span class="badge">{{ sayac }}</span></p>
    <form method="POST" action="/ekle">
      <input type="text" name="not_metni" placeholder="Yeni bir not yaz..." required>
      <button type="submit">Ekle</button>
    </form>
  </div>
  <div class="card">
    <h3>Kaydedilen Notlar ({{ notlar|length }})</h3>
    <ul>
      {% for not_item in notlar %}
        <li>{{ not_item }}</li>
      {% else %}
        <li>Henüz not eklenmedi.</li>
      {% endfor %}
    </ul>
  </div>
</body>
</html>
"""

@app.route("/")
def index():
    sayac = r.incr("ziyaret_sayaci")
    notlar = r.lrange("notlar", 0, -1)
    return render_template_string(HTML, sayac=sayac, notlar=notlar)

@app.route("/ekle", methods=["POST"])
def ekle():
    metin = request.form.get("not_metni", "").strip()
    if metin:
        r.lpush("notlar", metin)
    return redirect("/")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
