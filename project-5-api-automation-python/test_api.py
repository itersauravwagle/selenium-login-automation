
import requests


def test_get_single_post():
    url = "https://jsonplaceholder.typicode.com/posts/1"

    response = requests.get(url)

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == 1
    assert data["title"] != ""

    print("GET API test passed!")


def test_get_all_posts():
    url = "https://jsonplaceholder.typicode.com/posts"

    response = requests.get(url)

    assert response.status_code == 200

    data = response.json()

    assert isinstance(data, list)
    assert len(data) > 0

    print("GET All Posts API test passed!")

def test_create_post():
    url = "https://jsonplaceholder.typicode.com/posts"

    payload = {
        "title": "QA Automation",
        "body": "Learning API testing with Python",
        "userId": 1
    }

    response = requests.post(url, json=payload)

    assert response.status_code == 201

    data = response.json()

    assert data["title"] == "QA Automation"
    assert data["body"] == "Learning API testing with Python"
    assert data["userId"] == 1
    assert "id" in data

    print("POST API test passed!")

def test_update_post():
    url = "https://jsonplaceholder.typicode.com/posts/1"

    payload = {
        "id": 1,
        "title": "Updated QA Automation",
        "body": "Testing PUT request with Python",
        "userId": 1
    }

    response = requests.put(url, json=payload)

    assert response.status_code == 200

    data = response.json()

    assert data["title"] == "Updated QA Automation"
    assert data["body"] == "Testing PUT request with Python"
    assert data["id"] == 1

    print("PUT API test passed!")


def test_partial_update_post():
    url = "https://jsonplaceholder.typicode.com/posts/1"

    payload = {
        "title": "Partially Updated QA Post"
    }

    response = requests.patch(url, json=payload)

    assert response.status_code == 200

    data = response.json()

    assert data["title"] == "Partially Updated QA Post"
    assert data["id"] == 1

    print("PATCH API test passed!")


def test_delete_post():
        url = "https://jsonplaceholder.typicode.com/posts/1"

        response = requests.delete(url)

        assert response.status_code == 200

        print("DELETE API test passed!")