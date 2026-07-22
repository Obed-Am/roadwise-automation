from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from LoginPage import LoginPage

def test_valid_login():
    driver = webdriver.Chrome()
    driver.get("https://roadwisewebapp.up.railway.app/login")

    login_page = LoginPage(driver)
    login_page.login("john_doe", "password123")

    WebDriverWait(driver, 10).until(EC.url_contains("dashboard"))
    assert "dashboard" in driver.current_url

    driver.quit()


    