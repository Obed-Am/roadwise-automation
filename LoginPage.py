from selenium.webdriver.common.by import By

class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        

    def login(self, email, password):
        email_field = self.driver.find_element(By.CSS_SELECTOR, "input[type='text']")
        password_field = self.driver.find_element(By.CSS_SELECTOR, "input[type='password']")
        login_button = self.driver.find_element(By.XPATH, "//button[text()='Login']")

        email_field.send_keys(email)
        password_field.send_keys(password)
        login_button.click()
