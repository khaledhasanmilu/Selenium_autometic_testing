import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
from conftest import _login # Import _login

def test_dashboard_access(driver, base_url, email, password):
    
    print("\nRunning dashboard access test...")
    _login(driver, base_url, email, password)
    # Verify some element on the dashboard
    data = driver.find_element(By.XPATH, "/html/body/div[2]/div[2]/main/div/div/header/h1").text
    assert "Welcome back" in data
    print("Dashboard access test passed.")
