import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time


@pytest.fixture(scope="module")
def email():
    return "kh.milu338@gmail.com"

@pytest.fixture(scope="module")
def password():
    return "1234"

@pytest.fixture(scope="module")
def driver():
    # Setup: Initialize the WebDriver
    driver = webdriver.Chrome()
    driver.implicitly_wait(10)  # seconds
    yield driver
    # Teardown: Quit the WebDriver
    driver.quit()

@pytest.fixture(scope="module")
def base_url():
    return "http://localhost:3000"

def _navigate_to(driver, base_url, path):
    driver.get(f"{base_url}{path}")

def _login(driver, base_url, email, password):
    _navigate_to(driver, base_url, "/login")
    driver.find_element(By.ID, "login-email").send_keys(email)
    time.sleep(2)
    driver.find_element(By.ID, "login-password").send_keys(password)
    time.sleep(2)
    driver.find_element(By.ID, "login-submit").click()
    time.sleep(2)
    # Wait for dashboard to load
    assert "dashboard" in driver.current_url