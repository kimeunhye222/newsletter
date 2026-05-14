import logging
import os

from dotenv import load_dotenv
from flask import Flask, jsonify, request, send_file

from storage import subscribe_email

load_dotenv()

app = Flask(__name__, static_folder="static")
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger(__name__)


@app.after_request
def add_cors_headers(response):
    response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Methods"] = "GET, POST, OPTIONS"
    response.headers["Access-Control-Allow-Headers"] = "Content-Type"
    return response


@app.route("/")
def index():
    return send_file("index.html")


@app.route("/subscribe", methods=["POST"])
def subscribe():
    payload = request.get_json(silent=True) or request.form
    email = (payload.get("email") if payload else "")
    try:
        subscribe_email(email)
        return jsonify({"success": True, "message": "구독이 정상 등록되었습니다."})
    except ValueError as exc:
        return jsonify({"success": False, "message": str(exc)}), 400
    except Exception as exc:
        logger.exception("구독 처리 중 오류")
        return jsonify({"success": False, "message": "구독 처리 중 오류가 발생했습니다. 잠시 후 다시 시도해주세요."}), 500


if __name__ == "__main__":
    port = int(os.getenv("WEB_PORT", "5000"))
    app.run(host="0.0.0.0", port=port)
