"""Uygulama fabrikası: yapılandırma, loglama, hata yönetimi."""
import logging
import os
import sys
import time

from flask import Flask, g, jsonify, request
from werkzeug.exceptions import HTTPException

from .db import close_db, get_db, init_db
from .routes import bp
from .seed import seed_if_empty
from .services import ServiceError


def _setup_logging(app):
    # Loglar stdout'a yazılır: Docker ve Render/Railway log ekranları bunu okur.
    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(
        logging.Formatter("%(asctime)s %(levelname)s %(name)s: %(message)s")
    )
    app.logger.handlers = [handler]
    app.logger.setLevel(os.environ.get("LOG_LEVEL", "INFO").upper())
    app.logger.propagate = False


def create_app(test_config=None):
    app = Flask(__name__)
    app.config["DATABASE"] = os.environ.get("DATABASE_PATH", "library.db")
    if test_config:
        app.config.update(test_config)

    _setup_logging(app)

    @app.before_request
    def _start_timer():
        g.start = time.perf_counter()

    @app.after_request
    def _log_request(response):
        if request.path != "/health":  # health check logu doldurmasın
            ms = (time.perf_counter() - g.get("start", time.perf_counter())) * 1000
            app.logger.info(
                "%s %s -> %s (%.1f ms)", request.method, request.path,
                response.status_code, ms,
            )
        return response

    @app.errorhandler(ServiceError)
    def _service_error(err):
        app.logger.warning("İş kuralı hatası: %s (%s)", err.message, err.status)
        return jsonify({"error": err.message}), err.status

    @app.errorhandler(Exception)
    def _unexpected(err):
        if isinstance(err, HTTPException):  # 404, 405 vb. kendi koduyla dönsün
            return jsonify({"error": err.description}), err.code
        app.logger.exception("Beklenmeyen hata: %s", err)
        return jsonify({"error": "Sunucu hatası."}), 500

    app.teardown_appcontext(close_db)
    app.register_blueprint(bp)
    init_db(app)
    # Örnek veri: testlerde kapalı; SEED_DEMO_DATA=0 ile de kapatılabilir.
    if not app.config.get("TESTING") and os.environ.get("SEED_DEMO_DATA", "1") != "0":
        with app.app_context():
            if seed_if_empty(get_db()):
                app.logger.info("Veritabanı boştu: örnek veriler yüklendi.")
    app.logger.info("Uygulama başlatıldı (veritabanı: %s)", app.config["DATABASE"])
    return app
