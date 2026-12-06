"""HTTP uç noktaları."""
from datetime import datetime, timezone

from flask import Blueprint, current_app, jsonify, render_template, request

from . import services
from .db import get_db

bp = Blueprint("main", __name__)
VERSION = "1.0.0"


@bp.route("/")
def index():
    return render_template("index.html", version=VERSION)


@bp.route("/health")
def health():
    """Sağlık kontrolü: uygulama ve veritabanı ayakta mı?"""
    try:
        get_db().execute("SELECT 1").fetchone()
        db_status, code = "ok", 200
    except Exception:  # noqa: BLE001 - sağlık kontrolü her hatayı yakalamalı
        current_app.logger.exception("Health check: veritabanı hatası")
        db_status, code = "error", 503
    body = {
        "status": "ok" if code == 200 else "error",
        "database": db_status,
        "version": VERSION,
        "time": datetime.now(timezone.utc).isoformat(timespec="seconds"),
    }
    return jsonify(body), code


@bp.route("/books", methods=["GET"])
def books_list():
    return jsonify(services.search_books(get_db(), request.args.get("q")))


@bp.route("/books", methods=["POST"])
def books_create():
    data = request.get_json(silent=True) or {}
    book = services.add_book(
        get_db(), data.get("isbn"), data.get("title"), data.get("author"),
        data.get("copies", 1),
    )
    current_app.logger.info("Kitap eklendi id=%s isbn=%s", book["id"], book["isbn"])
    return jsonify(book), 201


@bp.route("/members", methods=["GET"])
def members_list():
    return jsonify(services.list_members(get_db()))


@bp.route("/members", methods=["POST"])
def members_create():
    data = request.get_json(silent=True) or {}
    member = services.add_member(get_db(), data.get("name"), data.get("email"))
    current_app.logger.info("Üye eklendi id=%s", member["id"])
    return jsonify(member), 201


@bp.route("/loans", methods=["GET"])
def loans_list():
    active = request.args.get("active") in ("1", "true", "yes")
    return jsonify(services.list_loans(get_db(), active_only=active))


@bp.route("/loans", methods=["POST"])
def loans_create():
    data = request.get_json(silent=True) or {}
    loan = services.lend_book(get_db(), data.get("book_id"), data.get("member_id"))
    current_app.logger.info(
        "Ödünç verildi loan=%s book=%s member=%s due=%s",
        loan["id"], loan["book_id"], loan["member_id"], loan["due_date"],
    )
    return jsonify(loan), 201


@bp.route("/loans/<int:loan_id>/return", methods=["POST"])
def loans_return(loan_id):
    loan = services.return_book(get_db(), loan_id)
    current_app.logger.info("İade alındı loan=%s ceza=%.2f TL", loan["id"], loan["fee"])
    return jsonify(loan)
