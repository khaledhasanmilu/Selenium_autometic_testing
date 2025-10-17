import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
from conftest import _login, _navigate_to # Import helper functions

def test_learning_queue_crud(driver, base_url, email, password):
    course_name = f"Test Course {int(time.time())}"
    tags_category = "Automation, Testing"
    total_amount = "100"
    link = "https://www.youtube.com/watch?v=test_video"
    deadline = "31-12-2025" # Assuming format

    print(f"\nRunning Learning Queue CRUD test for '{course_name}'...")

    _login(driver, base_url, email, password)
    _navigate_to(driver, base_url, "/learning")

    # 1. Click "Add learningitem" button
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "/html/body/div[2]/div[2]/main/div/div/div[1]/button" ))
    ).click()
    time.sleep(1) # Give time for form to appear

    # 2. Input course name
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "/html/body/div[2]/div[2]/main/div/div/div[2]/div/div[2]/div[1]/input" ))
    ).send_keys(course_name)
    time.sleep(1)

    # 3. Click "type youtube" button
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "/html/body/div[2]/div[2]/main/div/div/div[2]/div/div[2]/div[2]/div/button[1]" ))
    ).click()
    time.sleep(1)

    # 4. Input tags/category
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "/html/body/div[2]/div[2]/main/div/div/div[2]/div/div[2]/div[3]/input" ))
    ).send_keys(tags_category)
    time.sleep(1)

    # 5. Input total amount
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "/html/body/div[2]/div[2]/main/div/div/div[2]/div/div[2]/div[4]/div[1]/input" ))
    ).send_keys(total_amount)
    time.sleep(1)

    # 6. Input link
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "/html/body/div[2]/div[2]/main/div/div/div[2]/div/div[2]/div[5]/input" ))
    ).send_keys(link)
    time.sleep(1)

    # 7. Input deadline
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "/html/body/div[2]/div[2]/main/div/div/div[2]/div/div[2]/div[6]/input" ))
    ).send_keys(deadline)
    time.sleep(1)

    # 8. Click "add item" button
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "/html/body/div[2]/div[2]/main/div/div/div[2]/div/div[2]/div[7]/button[2]" ))
    ).click()
    time.sleep(2) # Give time for item to be added and page to update

    # 9. Verification: Check last Learning headline
    #    Assuming the headline contains the course_name
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, f"//*[contains(text(), '{course_name}')]" ))
    )
    print(f"Learning Queue CRUD test for '{course_name}' passed.")
