import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
from conftest import _navigate_to # Import _navigate_to

def test_add_income_entry(driver, base_url):
    income_description = f"Test Income Entry {int(time.time())}"
    income_amount = "2000"
    print(f"\nRunning Add Income Entry test for '{income_description}' with amount '{income_amount}'...")

    _navigate_to(driver, base_url, "/finance")


    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "/html/body/div[2]/div[2]/main/div/div/button" ))
    ).click()
    time.sleep(1) # Added sleep

    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "/html/body/div[2]/div[2]/main/div/div/div[2]/div/div[2]/div/div/button[1]" ))
    ).click()
    time.sleep(1) # Added sleep

    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "/html/body/div[2]/div[2]/main/div/div/div[2]/div/div[2]/div/div/button[1]" ))
    ).click()
    time.sleep(1) # Added sleep

    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "/html/body/div[2]/div[2]/main/div/div/div[2]/div/div[2]/div/div/input" ))
    ).send_keys(income_amount)
    time.sleep(1) # Added sleep

    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "/html/body/div[2]/div[2]/main/div/div/div[2]/div/div[2]/div/button" ))
    ).click()
    time.sleep(1) # Added sleep

    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "/html/body/div[2]/div[2]/main/div/div/div[2]/div/div[2]/div/input" ))
    ).send_keys(income_description)
    time.sleep(1) # Added sleep

    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "/html/body/div[2]/div[2]/main/div/div/div[2]/div/div[2]/div/button" ))
    ).click()
    time.sleep(2) # Added sleep

    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, f"/html/body/div[2]/div[2]/main/div/div/div[2]/div[1]/div[1]" ))
    )
    print(f"Add Income Entry test for '{income_description}' passed.")
