
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select


def test_dropdown_selection():
    driver = webdriver.Chrome()

    try:
        driver.get("https://the-internet.herokuapp.com/dropdown")

        dropdown_element = driver.find_element(By.ID, "dropdown")

        dropdown = Select(dropdown_element)

        dropdown.select_by_visible_text("Option 1")

        selected_option = dropdown.first_selected_option.text

        assert selected_option == "Option 1"

    finally:
        driver.quit()
