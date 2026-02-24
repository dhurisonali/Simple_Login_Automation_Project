from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Launch Browser
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

driver.get("https://the-internet.herokuapp.com/login")
driver.maximize_window()

# ----------- TEST CASE 1: VALID LOGIN ------------

print("Running Valid Login Test")

driver.find_element(By.ID, "username").send_keys("tomsmith")
driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")
driver.find_element(By.CLASS_NAME, "radius").click()

time.sleep(2)

if "secure" in driver.current_url:
    print("✅ Valid Login Successful")
else:
    print("❌ Valid Login Failed")

driver.back()

# ----------- TEST CASE 2: INVALID PASSWORD ------------

print("Running Invalid Password Test")

driver.find_element(By.ID, "username").send_keys("tomsmith")
driver.find_element(By.ID, "password").send_keys("wrongpassword")
driver.find_element(By.CLASS_NAME, "radius").click()

# Wait until error message appears
wait = WebDriverWait(driver, 20)
error_message = wait.until(
    EC.presence_of_element_located((By.ID, "flash"))
).text

if "invalid" in error_message.lower():
    print("✅ Invalid Password Test Passed")
else:
    print("❌ Invalid Password Test Failed")

driver.quit()