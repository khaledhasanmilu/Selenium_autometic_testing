import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
from conftest import _login # Import _login

def test_signin(driver, base_url, email, password):
    # Assuming a user 'testuser@example.com' with password 'password123' already exists
    # For a real scenario, you might want to create this user in setup or use a test-specific user.
    
    print(f"\nRunning signin test for {email}...")
    _login(driver, base_url, email, password)
    print(f"Signin test for {email} passed.")
