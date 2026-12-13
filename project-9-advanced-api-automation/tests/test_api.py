import pytest
import requests

import json
from pathlib import Path

def test_get_users(api_client):
    response = api_client.get(
        f"{api_client.base_url}/users"
    )

    assert response.status_code == 200

    data = response.json()

    assert len(data) > 0
    assert isinstance(data, list)
    assert data[0]["id"] == 1
    assert "name" in data[0]
    assert "email" in data[0]

def test_create_user():
    data_file = Path(__file__).resolve().parents[1] / "test_data" / "users.json"

    with open(data_file, "r") as file:
        test_data = json.load(file)

    payload = test_data["valid_user"]

    url = "https://jsonplaceholder.typicode.com/users"

    response = requests.post(url, json=payload)

    assert response.status_code == 201

    data = response.json()

    assert data["name"] == payload["name"]
    assert data["username"] == payload["username"]
    assert data["email"] == payload["email"]
    assert "id" in data


def test_create_user():
    url = "https://jsonplaceholder.typicode.com/users"

    payload = {
        "name": "Saurav Wagle",
        "username": "saurav",
        "email": "saurav@example.com"
    }

    response = requests.post(url, json=payload)

    assert response.status_code == 201

    data = response.json()

    assert data["name"] == "Saurav Wagle"
    assert data["username"] == "saurav"
    assert data["email"] == "saurav@example.com"
    assert "id" in data

def test_update_user():
    url = "https://jsonplaceholder.typicode.com/users/1"

    payload = {
        "id": 1,
        "name": "Updated Saurav",
        "username": "updated_user",
        "email": "updated@example.com"
    }

    response = requests.put(url, json=payload)

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == 1
    assert data["name"] == "Updated Saurav"
    assert data["username"] == "updated_user"
    assert data["email"] == "updated@example.com"

def test_patch_user():
    url = "https://jsonplaceholder.typicode.com/users/1"

    payload = {
        "name": "Partially Updated User"
    }

    response = requests.patch(url, json=payload)

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == 1
    assert data["name"] == "Partially Updated User"

def test_delete_user():
    url = "https://jsonplaceholder.typicode.com/users/1"

    response = requests.delete(url)

    assert response.status_code == 200

def test_get_invalid_user():
    url = "https://jsonplaceholder.typicode.com/users/9999"

    response = requests.get(url)

    assert response.status_code == 404

def test_response_content_type():
    url = "https://jsonplaceholder.typicode.com/users"

    response = requests.get(url)

    assert response.status_code == 200

    assert "application/json" in response.headers["Content-Type"]

def test_api_response_time():
    import time

    url = "https://jsonplaceholder.typicode.com/users"

    start_time = time.perf_counter()

    response = requests.get(url, timeout=15)

    end_time = time.perf_counter()

    response_time = end_time - start_time

    assert response.status_code == 200

    assert response_time < 10

@pytest.mark.parametrize("user_id", [0, 9999, -1])
def test_invalid_user_ids(user_id):
    url = f"https://jsonplaceholder.typicode.com/users/{user_id}"

    response = requests.get(url)

    assert response.status_code == 404