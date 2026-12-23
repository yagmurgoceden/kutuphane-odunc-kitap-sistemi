"""API testleri: uçtan uca HTTP akışı ve health check."""


def test_health_endpoint_reports_ok(client):
    res = client.get("/health")
    assert res.status_code == 200
    body = res.get_json()
    assert body["status"] == "ok"
    assert body["database"] == "ok"


def test_index_page_loads(client):
    res = client.get("/")
    assert res.status_code == 200
    assert "Kütüphane" in res.get_data(as_text=True)


def test_full_loan_flow_over_http(client):
    book = client.post("/books", json={
        "isbn": "978-1", "title": "Temiz Kod", "author": "Robert C. Martin", "copies": 2,
    })
    assert book.status_code == 201
    member = client.post("/members", json={"name": "Mehmet Demir", "email": "m@ornek.com"})
    assert member.status_code == 201

    loan = client.post("/loans", json={
        "book_id": book.get_json()["id"], "member_id": member.get_json()["id"],
    })
    assert loan.status_code == 201

    books = client.get("/books?q=Temiz").get_json()
    assert books[0]["available_copies"] == 1

    returned = client.post(f"/loans/{loan.get_json()['id']}/return")
    assert returned.status_code == 200
    assert returned.get_json()["return_date"] is not None


def test_invalid_input_returns_400_with_message(client):
    res = client.post("/books", json={"isbn": "", "title": "X", "author": "Y"})
    assert res.status_code == 400
    assert "error" in res.get_json()


def test_unknown_route_returns_json_404(client):
    res = client.get("/yok-boyle-bir-sayfa")
    assert res.status_code == 404
    assert res.get_json()["error"]


def test_seed_demo_data_loaded_only_when_empty(tmp_path):
    """Boş veritabanına örnek veri yüklenir; ikinci başlatmada tekrarlanmaz."""
    from app import create_app
    cfg = {"DATABASE": str(tmp_path / "seed.db")}
    first = create_app(cfg).test_client()
    assert len(first.get("/books").get_json()) == 5
    assert len(first.get("/members").get_json()) == 3
    again = create_app(cfg).test_client()  # veri dolu: tekrar eklenmemeli
    assert len(again.get("/books").get_json()) == 5
