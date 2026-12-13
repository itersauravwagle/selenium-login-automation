
from selenium import webdriver
from selenium.webdriver.common.by import By


def test_javascript_alerts():
    driver = webdriver.Chrome()

    try:
        driver.get("https://the-internet.herokuapp.com/javascript_alerts")

        # Test 1: JS Alert
        driver.find_element(
            By.XPATH, "//button[text()='Click for JS Alert']"
        ).click()

        alert = driver.switch_to.alert
        alert.accept()

        result = driver.find_element(By.ID, "result").text
        assert result == "You successfully clicked an alert"

        # Test 2: JS Confirm
        driver.find_element(
            By.XPATH, "//button[text()='Click for JS Confirm']"
        ).click()

        alert = driver.switch_to.alert
        alert.dismiss()

        result = driver.find_element(By.ID, "result").text
        assert result == "You clicked: Cancel"

        # Test 3: JS Prompt
        driver.find_element(
            By.XPATH, "//button[text()='Click for JS Prompt']"
        ).click()

        alert = driver.switch_to.alert
        alert.send_keys("Hello Selenium")
        alert.accept()

        result = driver.find_element(By.ID, "result").text
        assert result == "You entered: Hello Selenium"

    finally:
        driver.quit()
