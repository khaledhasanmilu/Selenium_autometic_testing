import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
from conftest import _login, _navigate_to # Import helper functions

def test_quicdoc_access(driver, base_url, email, password):
    print("\nRunning QuicDoc access test...")

    # _login(driver, base_url, email, password) 
    _navigate_to(driver, base_url, "/quickdock") # Assuming /quickdock is the path

    time.sleep(2)  # Wait for the page to load
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "/html/body/div[2]/div[2]/main/div/div/div[2]/div[2]/div[1]" ))
    ).click()

    time.sleep(2)  # Wait for the page to load
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "/html/body/div[2]/div[2]/main/div/div/div[2]/div[3]/div[1]/div" ))
    ).click()

    # Handle potential new window/tab
    original_window = driver.current_window_handle
    WebDriverWait(driver, 10).until(EC.number_of_windows_to_be(2))
    for window_handle in driver.window_handles:
        if window_handle != original_window:
            driver.switch_to.window(window_handle)
            break

    # 3. Verify that 'prothom alo paper is open' by checking the URL
    WebDriverWait(driver, 10).until(EC.url_contains("prothomalo.com"))
    print("QuicDoc access test passed.")
