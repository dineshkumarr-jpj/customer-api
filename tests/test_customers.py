
from src.key import API_KEY

AUTH_HEADERS = {"X-API-Key": API_KEY}


def test_create_customer(client):
    response = client.post(
        "/customers",
        json={
            "name": "Arun",
            "email": "arun@test.com",
            "phone": "9876543210",
            "city": "Chennai"
        },
        headers=AUTH_HEADERS
    )

    assert response.status_code == 201
    assert response.json()["name"] == "Arun"


def test_get_all_customers(client):
    response = client.get(
        "/customers",
        headers=AUTH_HEADERS
    )

    assert response.status_code == 200


def test_get_customer_not_found(client):
    response = client.get(
        "/customers/999",
        headers=AUTH_HEADERS
    )

    assert response.status_code == 404


def test_update_customer_not_found(client):
    response = client.put(
        "/customers/999",
        json={"name": "New Name"},
        headers=AUTH_HEADERS
    )

    assert response.status_code == 404


def test_delete_customer_not_found(client):
    response = client.delete(
        "/customers/999",
        headers=AUTH_HEADERS
    )

    assert response.status_code == 404


def test_duplicate_customer_email(client):
    customer = {
        "name": "Arun",
        "email": "duplicate@test.com"
    }

    client.post(
        "/customers",
        json=customer,
        headers=AUTH_HEADERS
    )

    response = client.post(
        "/customers",
        json=customer,
        headers=AUTH_HEADERS
    )

    assert response.status_code == 409


def test_missing_required_field(client):
    response = client.post(
        "/customers",
        json={"email": "test@test.com"},
        headers=AUTH_HEADERS
    )

    assert response.status_code == 422


def test_missing_api_key(client):
    response = client.get("/customers")

    assert response.status_code == 401
