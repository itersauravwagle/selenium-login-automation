import requests


BASE_URL = "https://jsonplaceholder.typicode.com"


def test_get_posts():
    response = requests.get(f"{BASE_URL}/posts", timeout=15)

    assert response.status_code == 200

    data = response.json()

    assert isinstance(data, list)
    assert len(data) > 0
    assert "title" in data[0]
    assert "body" in data[0]


def test_get_single_post():
    response = requests.get(f"{BASE_URL}/posts/1", timeout=15)

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == 1
    assert "title" in data


def test_create_post():
    payload = {
        "title": "QA Automation",
        "body": "End-to-end testing project",
        "userId": 1
    }

    response = requests.post(
        f"{BASE_URL}/posts",
        json=payload,
        timeout=15
    )

    assert response.status_code == 201

    data = response.json()

    assert data["title"] == payload["title"]
    assert data["body"] == payload["body"]
    assert data["userId"] == payload["userId"]
    assert "id" in data