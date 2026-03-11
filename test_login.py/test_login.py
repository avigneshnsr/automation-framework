from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
import time

# Setup driver
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

# Open website
driver.get("https://example.com/login")

# Maximize window
driver.maximize_window()

# Enter username
driver.find_element(By.NAME, "username").send_keys("testuser")

# Enter password
driver.find_element(By.NAME, "password").send_keys("testpassword")

# Click login button
driver.find_element(By.ID, "login").click()

time.sleep(3)

# Close browser
driver.quit()