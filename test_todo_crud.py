import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
from conftest import _navigate_to # Import _navigate_to

def test_todo_crud(driver, base_url):
    
    todo_title = f"Test Todo {int(time.time())}"
    print(f"\nRunning To-Do CRUD test for '{todo_title}'...")

   # _login(driver, base_url, email, password)
    _navigate_to(driver, base_url, "/todo")
    time.sleep(2)
    # Create
    driver.find_element(By.XPATH, "/html/body/div[2]/div[2]/main/div/div/div[1]/div[2]/div/button[2]").click()
    time.sleep(2)
    driver.find_element(By.CSS_SELECTOR, "body > div.min-h-screen.flex.bg-gradient-to-br.from-slate-50.via-blue-50.to-purple-50 > div.flex-1.flex.flex-col.min-w-0 > main > div > div > div:nth-child(2) > div.bg-white.rounded-xl.p-4.shadow-sm.border.border-gray-200.mb-6 > div.flex.flex-col.sm\:flex-row.gap-3.items-start.sm\:items-center.justify-between > button").click()
    
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "/html/body/div[2]/div[2]/main/div/div/div[3]/div/form/div[1]/input"))
    ).send_keys(todo_title)

    time.sleep(2)

    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "/html/body/div[2]/div[2]/main/div/div/div[3]/div/form/div[2]/textarea"))
    ).send_keys("This is a test todo item created during automated testing.")

    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "/html/body/div[2]/div[2]/main/div/div/div[3]/div/form/div[3]/div[1]/input"))
    ).send_keys("12-12-2025")
    time.sleep(1)

    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "/html/body/div[2]/div[2]/main/div/div/div[3]/div/form/div[6]/textarea"))
    ).send_keys("Additional notes for the test to do item.")
    time.sleep(1)   
    driver.find_element(By.XPATH, "/html/body/div[2]/div[2]/main/div/div/div[3]/div/form/div[7]/button[2]" ).click()
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, f"/html/body/div[2]/div[2]/main/div/div/div[3]/div/form/div[7]/button[2]" ))
    )
    time.sleep(1)
    print("To-Do Create passed.")