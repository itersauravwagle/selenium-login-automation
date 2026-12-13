import pytest
import requests


@pytest.fixture
def api_client():
    session = requests.Session()

    session.base_url = "https://jsonplaceholder.typicode.com"

    yield session

    session.close()