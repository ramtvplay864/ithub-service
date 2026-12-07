from flask import Flask, jsonify
import os
import logging

app = Flask(__name__)
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger("ithub-service")

@app.route("/")
def home():
    logger.info("action=home_page result=ok")
    return "<h1>Сервис ITHUB работает!</h1><p>Загляните на /health</p>"

@app.route("/health")
def health():
    logger.info("action=health_check result=ok")
    return jsonify(status="ok", service="ithub-service"), 200

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)