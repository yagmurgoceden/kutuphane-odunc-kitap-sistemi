"""İş mantığı: kitap, üye, ödünç ve iade kuralları (Flask'tan bağımsız, test edilebilir)."""
import sqlite3
from datetime import date, timedelta

LOAN_DAYS = 14          # ödünç süresi (gün)
MAX_ACTIVE_LOANS = 3    # bir üyenin aynı anda alabileceği kitap
DAILY_FEE = 2.0         # gecikme cezası (TL / gün)


class ServiceError(Exception):
    """Kullanıcıya gösterilecek, HTTP durum kodu taşıyan iş kuralı hatası."""

    def __init__(self, message, status=400):
        super().__init__(message)
        self.message = message
        self.status = status


def _clean(value, field):
    if not isinstance(value, str) or not value.strip():
        raise ServiceError(f"'{field}' alanı boş olamaz.", 400)
    return value.strip()


def calculate_fee(due_date, return_date):
    """Teslim tarihinden sonraki her gün için ceza hesaplar."""
    late_days = (return_date - due_date).days
    return max(0, late_days) * DAILY_FEE


# ---------- Fonksiyon 1: Kitap ekleme ----------
def add_book(db, isbn, title, author, copies=1):
    isbn = _clean(isbn, "isbn")
    title = _clean(title, "title")
    author = _clean(author, "author")
    if isinstance(copies, bool) or not isinstance(copies, int) or copies < 1:
        raise ServiceError("'copies' en az 1 olan bir tam sayı olmalıdır.", 400)
    try:
        cur = db.execute(
            "INSERT INTO books (isbn, title, author, total_copies, available_copies) "
            "VALUES (?, ?, ?, ?, ?)",
            (isbn, title, author, copies, copies),
        )
        db.commit()
    except sqlite3.IntegrityError:
        raise ServiceError("Bu ISBN ile kayıtlı bir kitap zaten var.", 409)
    return get_book(db, cur.lastrowid)


def get_book(db, book_id):
    row = db.execute("SELECT * FROM books WHERE id = ?", (book_id,)).fetchone()
    if row is None:
        raise ServiceError("Kitap bulunamadı.", 404)
    return dict(row)


# ---------- Fonksiyon 2: Kitap arama / listeleme ----------
def search_books(db, query=None):
    if query and query.strip():
        like = f"%{query.strip()}%"
        rows = db.execute(
            "SELECT * FROM books WHERE title LIKE ? OR author LIKE ? OR isbn LIKE ? "
            "ORDER BY title",
            (like, like, like),
        ).fetchall()
    else:
        rows = db.execute("SELECT * FROM books ORDER BY title").fetchall()
    return [dict(r) for r in rows]


# ---------- Fonksiyon 3: Üye ekleme ----------
def add_member(db, name, email):
    name = _clean(name, "name")
    email = _clean(email, "email")
    if "@" not in email:
        raise ServiceError("Geçerli bir e-posta adresi giriniz.", 400)
    try:
        cur = db.execute("INSERT INTO members (name, email) VALUES (?, ?)", (name, email))
        db.commit()
    except sqlite3.IntegrityError:
        raise ServiceError("Bu e-posta ile kayıtlı bir üye zaten var.", 409)
    return dict(db.execute("SELECT * FROM members WHERE id = ?", (cur.lastrowid,)).fetchone())


def list_members(db):
    return [dict(r) for r in db.execute("SELECT * FROM members ORDER BY name").fetchall()]


# ---------- Fonksiyon 4: Ödünç verme ----------
def lend_book(db, book_id, member_id, today=None):
    today = today or date.today()
    book = get_book(db, book_id)
    member = db.execute("SELECT id FROM members WHERE id = ?", (member_id,)).fetchone()
    if member is None:
        raise ServiceError("Üye bulunamadı.", 404)
    if book["available_copies"] < 1:
        raise ServiceError("Bu kitabın müsait kopyası kalmadı.", 409)
    active = db.execute(
        "SELECT COUNT(*) FROM loans WHERE member_id = ? AND return_date IS NULL",
        (member_id,),
    ).fetchone()[0]
    if active >= MAX_ACTIVE_LOANS:
        raise ServiceError(
            f"Üye aynı anda en fazla {MAX_ACTIVE_LOANS} kitap alabilir.", 409
        )
    due = today + timedelta(days=LOAN_DAYS)
    cur = db.execute(
        "INSERT INTO loans (book_id, member_id, loan_date, due_date) VALUES (?, ?, ?, ?)",
        (book_id, member_id, today.isoformat(), due.isoformat()),
    )
    db.execute(
        "UPDATE books SET available_copies = available_copies - 1 WHERE id = ?", (book_id,)
    )
    db.commit()
    return get_loan(db, cur.lastrowid)


def get_loan(db, loan_id):
    row = db.execute("SELECT * FROM loans WHERE id = ?", (loan_id,)).fetchone()
    if row is None:
        raise ServiceError("Ödünç kaydı bulunamadı.", 404)
    return dict(row)


def list_loans(db, active_only=False):
    sql = (
        "SELECT l.*, b.title AS book_title, m.name AS member_name "
        "FROM loans l JOIN books b ON b.id = l.book_id "
        "JOIN members m ON m.id = l.member_id"
    )
    if active_only:
        sql += " WHERE l.return_date IS NULL"
    sql += " ORDER BY l.id DESC"
    return [dict(r) for r in db.execute(sql).fetchall()]


# ---------- Fonksiyon 5: İade alma ve ceza hesabı ----------
def return_book(db, loan_id, today=None):
    today = today or date.today()
    loan = get_loan(db, loan_id)
    if loan["return_date"] is not None:
        raise ServiceError("Bu kitap zaten iade edilmiş.", 409)
    fee = calculate_fee(date.fromisoformat(loan["due_date"]), today)
    db.execute(
        "UPDATE loans SET return_date = ?, fee = ? WHERE id = ?",
        (today.isoformat(), fee, loan_id),
    )
    db.execute(
        "UPDATE books SET available_copies = available_copies + 1 WHERE id = ?",
        (loan["book_id"],),
    )
    db.commit()
    return get_loan(db, loan_id)
