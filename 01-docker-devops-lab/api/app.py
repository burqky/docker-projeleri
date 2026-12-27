from flask import Flask, jsonify
import os
import pymysql

app = Flask(__name__)

@app.route("/")
def index():
    isim = os.environ.get("KULLANICI_ADI", "Docker")
    return f"Merhaba {isim}! Python Flask API konteynerde calisiyor."

@app.route("/durum")
def durum():
    try:
        conn = pymysql.connect(
            host=os.environ.get("DB_HOST", "db"),
            user="root",
            password=os.environ.get("DB_PASSWORD", "sifre123"),
            database=os.environ.get("DB_NAME", "mydb"),
            connect_timeout=3,
        )
        conn.close()
        db_durum = "bagli"
    except Exception as e:
        db_durum = f"hata: {e}"

    return jsonify({"servis": "python-api", "veritabani": db_durum})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
