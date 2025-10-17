import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
from conftest import _navigate_to # Import _navigate_to

def test_travel_tracker_crud(driver, base_url):
    destination = f"Test Destination {int(time.time())}"
    print(f"\nRunning Travel Tracker CRUD test for '{destination}'...")

    _navigate_to(driver, base_url, "/travel")

    # Create
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "/html/body/div[2]/div[2]/main/div/div/div[1]/button" ))
    ).click()
    time.sleep(1)   
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "/html/body/div[2]/div[2]/main/div/div/div[2]/div/div[2]/div[1]/input"))
    ).send_keys("Test Location")
    driver.find_element(By.XPATH, "/html/body/div[2]/div[2]/main/div/div/div[2]/div/div[2]/div[2]/input").send_keys("Test Destination")
    time.sleep(2) 
    driver.find_element(By.XPATH, "/html/body/div[2]/div[2]/main/div/div/div[2]/div/div[2]/div[3]/div[1]/input").send_keys("05-12-2025")
    time.sleep(1)
    driver.find_element(By.XPATH, "/html/body/div[2]/div[2]/main/div/div/div[2]/div/div[2]/div[3]/div[2]/input").send_keys("10-12-2025")
    time.sleep(1) 
    driver.find_element(By.XPATH, "/html/body/div[2]/div[2]/main/div/div/div[2]/div/div[2]/div[4]/input").send_keys("5000")
    time.sleep(1)
    driver.find_element(By.XPATH, "/html/body/div[2]/div[2]/main/div/div/div[2]/div/div[2]/div[5]/textarea").send_keys("Day-1: Sightseeing\nDay-2: Beach\nDay-3: Shopping")
    time.sleep(1)
    driver.find_element(By.XPATH, "/html/body/div[2]/div[2]/main/div/div/div[2]/div/div[2]/div[6]/button[2]" ).click()
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "/html/body/div[2]/div[2]/main/div/div/div[1]/button"))
    )
    print("Travel Tracker Create passed.")