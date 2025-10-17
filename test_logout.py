import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
from conftest import _login, _navigate_to # Import helper functions

def test_logout(driver, base_url, email, password):
    print("\nRunning Logout test...")

    _login(driver, base_url, email, password) 
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "/html/body/div[2]/div[2]/header/div/div[2]/div[2]/button/div" ))
    ).click()
    time.sleep(2)

    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "/html/body/div[2]/div[2]/header/div/div[2]/div[2]/div/button/span" ))
    )
    print("Logout test passed.")