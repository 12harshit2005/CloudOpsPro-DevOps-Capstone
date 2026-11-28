import json
import logging
import os
import time
from datetime import datetime, timezone
from flask import Flask, jsonify, request
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST

REQUESTS = Counter("cloudops_http_requests_total", "HTTP requests", ["method", "endpoint", "status"])
LATENCY = Histogram("cloudops_http_request_duration_seconds", "Request latency", ["endpoint"])
TASKS = []

class JsonFormatter(logging.Formatter):
    def format(self, record):
        return json.dumps({
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "level": record.levelname,
            "message": record.getMessage(),
            "service": "cloudops-api"
        })

handler = logging.StreamHandler()
handler.setFormatter(JsonFormatter())
logging.basicConfig(level=os.getenv("LOG_LEVEL", "INFO"), handlers=[handler])
logger = logging.getLogger("cloudops")

def create_app():
    app = Flask(__name__)
    app.config["MAX_CONTENT_LENGTH"] = 16 * 1024

    @app.before_request
    def start_timer():
        request.start_time = time.time()

    @app.after_request
    def record_metrics(response):
        endpoint = request.endpoint or "unknown"
        elapsed = time.time() - getattr(request, "start_time", time.time())
        LATENCY.labels(endpoint).observe(elapsed)
        REQUESTS.labels(request.method, endpoint, str(response.status_code)).inc()
        logger.info("%s %s %s", request.method, request.path, response.status_code)
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        return response

    @app.get("/")
    def index():
        return jsonify({
            "service": "CloudOps Pro Task API",
            "version": os.getenv("APP_VERSION", "1.0.0"),
            "docs": "Use GET/POST /tasks"
        })

    @app.get("/health")
    def health():
        return jsonify({"status": "healthy"}), 200

    @app.get("/ready")
    def ready():
        return jsonify({"status": "ready"}), 200

    @app.get("/tasks")
    def list_tasks():
        return jsonify({"items": TASKS, "count": len(TASKS)}), 200

    @app.post("/tasks")
    def create_task():
        data = request.get_json(silent=True) or {}
        title = data.get("title")
        if not isinstance(title, str) or not title.strip() or len(title) > 120:
            return jsonify({"error": "title must be a non-empty string up to 120 characters"}), 400
        task = {"id": len(TASKS) + 1, "title": title.strip(), "completed": False}
        TASKS.append(task)
        return jsonify(task), 201

    @app.get("/metrics")
    def metrics():
        return generate_latest(), 200, {"Content-Type": CONTENT_TYPE_LATEST}

    @app.errorhandler(413)
    def too_large(_):
        return jsonify({"error": "request too large"}), 413

    return app

app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "5000")))
