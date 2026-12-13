import pytest
import json
from pathlib import Path
from pages.login_page import LoginPage


data_file = Path(__file__).resolve().parents[1] / "test_data" / "users.json"

with open(data_file, "r") as file:
    test_data = json.load(file)


@pytest.mark.parametrize(
    "user",
    test_data["valid_users"]
)
def test_valid_login(driver, user):
    login_page = LoginPage(driver)

    login_page.open()
    login_page.login(user["username"], user["password"])

    assert "inventory.html" in driver.current_url


def test_invalid_login(driver):
    login_page = LoginPage(driver)

    login_page.open()

    user = test_data["invalid_user"]

    login_page.login(user["username"], user["password"])

    error_message = login_page.get_error_message()

    assert "Username and password do not match" in error_message


def test_empty_login(driver):
    login_page = LoginPage(driver)

    login_page.open()
    login_page.click_login()

    error_message = login_page.get_error_message()

    assert "Username is required" in error_message