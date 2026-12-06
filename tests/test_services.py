"""Birim testleri: iş kuralları (stok, limit, ceza)."""
from datetime import date, timedelta

import pytest

from app import services
from app.services import ServiceError


def make_book(db, isbn="111", copies=1):
    return services.add_book(db, isbn, "Tutunamayanlar", "Oğuz Atay", copies)


def make_member(db, email="a@ornek.com"):
    return services.add_member(db, "Ayşe Yılmaz", email)


def test_add_book_sets_available_copies_equal_to_total(db):
    book = make_book(db, copies=3)
    assert book["total_copies"] == 3
    assert book["available_copies"] == 3


def test_add_book_rejects_duplicate_isbn(db):
    make_book(db, isbn="999")
    with pytest.raises(ServiceError) as err:
        make_book(db, isbn="999")
    assert err.value.status == 409


def test_search_books_finds_by_title_and_author(db):
    make_book(db, isbn="1")
    services.add_book(db, "2", "Sapiens", "Yuval Noah Harari", 1)
    assert len(services.search_books(db, "Tutunamayanlar")) == 1
    assert len(services.search_books(db, "harari")) == 1
    assert len(services.search_books(db, None)) == 2


def test_lend_book_decreases_stock_and_sets_due_date(db):
    book, member = make_book(db), make_member(db)
    today = date(2026, 12, 1)
    loan = services.lend_book(db, book["id"], member["id"], today=today)
    assert loan["due_date"] == (today + timedelta(days=services.LOAN_DAYS)).isoformat()
    assert services.get_book(db, book["id"])["available_copies"] == 0


def test_lend_book_fails_when_no_copy_left(db):
    book = make_book(db, copies=1)
    m1, m2 = make_member(db, "a@o.com"), make_member(db, "b@o.com")
    services.lend_book(db, book["id"], m1["id"])
    with pytest.raises(ServiceError) as err:
        services.lend_book(db, book["id"], m2["id"])
    assert err.value.status == 409


def test_member_cannot_exceed_loan_limit(db):
    member = make_member(db)
    for i in range(services.MAX_ACTIVE_LOANS):
        b = services.add_book(db, f"isbn{i}", f"Kitap {i}", "Yazar", 1)
        services.lend_book(db, b["id"], member["id"])
    extra = services.add_book(db, "extra", "Fazla Kitap", "Yazar", 1)
    with pytest.raises(ServiceError) as err:
        services.lend_book(db, extra["id"], member["id"])
    assert err.value.status == 409


def test_return_on_time_has_no_fee_and_restores_stock(db):
    book, member = make_book(db), make_member(db)
    start = date(2026, 12, 1)
    loan = services.lend_book(db, book["id"], member["id"], today=start)
    result = services.return_book(db, loan["id"], today=start + timedelta(days=10))
    assert result["fee"] == 0
    assert services.get_book(db, book["id"])["available_copies"] == 1


def test_return_late_calculates_fee(db):
    book, member = make_book(db), make_member(db)
    start = date(2026, 12, 1)
    loan = services.lend_book(db, book["id"], member["id"], today=start)
    late_return = start + timedelta(days=services.LOAN_DAYS + 5)
    result = services.return_book(db, loan["id"], today=late_return)
    assert result["fee"] == 5 * services.DAILY_FEE


def test_return_twice_is_rejected(db):
    book, member = make_book(db), make_member(db)
    loan = services.lend_book(db, book["id"], member["id"])
    services.return_book(db, loan["id"])
    with pytest.raises(ServiceError) as err:
        services.return_book(db, loan["id"])
    assert err.value.status == 409


def test_calculate_fee_is_zero_before_due_date():
    assert services.calculate_fee(date(2026, 12, 10), date(2026, 12, 5)) == 0
