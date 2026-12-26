
"""
Tugas 12 - Aplikasi Flask sederhana untuk dideploy ke platform PaaS.
"""

import os
import datetime
from flask import Flask, jsonify

app = Flask(__name__)

NAMA_KELOMPOK = "FoodGo - Kelompok Chartika and friends"


@app.route("/")
def index():
    # TODO 1: kembalikan response yang menampilkan NAMA_KELOMPOK dan
    # waktu server saat ini (datetime.datetime.now()).

    waktu_server = datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S")

    return f"""
    <!DOCTYPE html>
    <html lang="id">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>FoodGo - Implementasi PaaS</title>
    </head>
    <body>
        <h1>FoodGo</h1>
        <h2>Implementasi Platform as a Service (PaaS)</h2>

        <p><strong>Nama Kelompok:</strong> {NAMA_KELOMPOK}</p>
        <p><strong>Waktu Server:</strong> {waktu_server}</p>

        <p>Status: Aplikasi berhasil dijalankan.</p>

        <p>
            Endpoint Health Check:
            <a href="/health">Periksa Status Aplikasi</a>
        </p>
    </body>
    </html>
    """


@app.route("/health")
def health():
    # TODO 2: kembalikan JSON status sehat, mis. {"status": "ok", "timestamp": ...}

    waktu_server = datetime.datetime.now().isoformat()

    return jsonify({
        "status": "ok",
        "application": "FoodGo",
        "timestamp": waktu_server
    }), 200


if __name__ == "__main__":
    # Platform PaaS umumnya menyediakan PORT lewat environment variable.
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
