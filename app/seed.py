"""Demo için örnek veri: veritabanı boşsa (ör. Render yeniden başlayınca) otomatik yüklenir."""
from datetime import date, timedelta

BOOKS = [
    ("9780132350884", "Clean Code", "Robert C. Martin", 3),
    ("9780201616224", "The Pragmatic Programmer", "Andrew Hunt", 2),
    ("9781491950296", "Building Microservices", "Sam Newman", 2),
    ("9781942788294", "The Phoenix Project", "Gene Kim", 1),
    ("9780596517748", "JavaScript: The Good Parts", "Douglas Crockford", 2),
]
MEMBERS = [
    ("Ayşe Yılmaz", "ayse@example.com"),
    ("Mehmet Demir", "mehmet@example.com"),
    ("Zeynep Kaya", "zeynep@example.com"),
]


def seed_if_empty(db):
    """Kitap ve üye tabloları boşsa örnek kayıtları ekler. Eklediyse True döner."""
    has_data = db.execute(
        "SELECT (SELECT COUNT(*) FROM books) + (SELECT COUNT(*) FROM members)"
    ).fetchone()[0]
    if has_data:
        return False
    for isbn, title, author, copies in BOOKS:
        db.execute(
            "INSERT INTO books (isbn, title, author, total_copies, available_copies)"
            " VALUES (?, ?, ?, ?, ?)", (isbn, title, author, copies, copies))
    for name, email in MEMBERS:
        db.execute("INSERT INTO members (name, email) VALUES (?, ?)", (name, email))
    # Bir aktif ödünç: Ayşe, Clean Code'u 3 gün önce aldı
    today = date.today()
    db.execute(
        "INSERT INTO loans (book_id, member_id, loan_date, due_date) VALUES (1, 1, ?, ?)",
        ((today - timedelta(days=3)).isoformat(), (today + timedelta(days=11)).isoformat()))
    db.execute("UPDATE books SET available_copies = available_copies - 1 WHERE id = 1")
    db.commit()
    return True
