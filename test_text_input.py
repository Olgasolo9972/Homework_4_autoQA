import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
import time


@pytest.fixture
def driver():
    driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
    driver.maximize_window()
    yield driver
    driver.quit()


def test_button_text_changes(driver):
    driver.get("http://uitestingplayground.com/textinput")
    input_field = driver.find_element(By.ID, "newButtonName")
    input_field.send_keys("ITCH")
    button = driver.find_element(By.ID, "updatingButton")
    button.click()
    time.sleep(1)
    assert button.text == "ITCH", f"Ожидалось 'ITCH', но получено '{button.text}'"
