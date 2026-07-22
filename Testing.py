from selenium import webdriver
from selenium.webdriver.common.by import By #you don't need to import this if you are using the find_element_by_* methods
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://roadwisewebapp.up.railway.app/login")

email_field = driver.find_element(By.CSS_SELECTOR, "input[type='text']")

password_field = driver.find_element(By.CSS_SELECTOR, "input[type='password']")
print("Found it! Is it displayed on screen?", password_field.is_displayed())

# By already covers this, since By.XPATH comes from the same By class you already imported
login_button = driver.find_element(By.XPATH, "//button[text()='Login']")

email_field.send_keys("john_doe")  # Replace with the actual email

password_field.send_keys("password123")  # Replace with the actual password
print("whats in the field now?", password_field.get_attribute("value"))


login_button.click()

wait = WebDriverWait(driver, 10)
wait.until(EC.url_contains("dashboard"))
print("Login successful!")

input("Press Enter to close the browser...")

