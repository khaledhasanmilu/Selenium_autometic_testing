import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
from conftest import _navigate_to # Import _navigate_to

def test_signup(driver, base_url): # email and password are not used directly in this test, but generated
    name = "Pytest User"
    email = f"pytest_user_{int(time.time())}@example.com" # Unique email for each run
    password = "password123"
    print(f"\nRunning signup test for {email}...")

    _navigate_to(driver, base_url, "/signup")
    driver.find_element(By.ID, "signup-name").send_keys(name)
    time.sleep(1)
    driver.find_element(By.ID, "signup-email").send_keys(email)
    driver.find_element(By.ID, "signup-password").send_keys(password)
    driver.find_element(By.ID, "signup-submit").click()
    time.sleep(2)
    alert = driver.switch_to.alert
    alert_text = alert.text
    print(f"Alert message: {alert_text}")
    alert.accept()
    assert "Signup successful" in alert_text
