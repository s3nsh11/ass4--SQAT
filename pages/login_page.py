from pages.base_page import BasePage
from selenium.webdriver.common.by import By
import time

class LoginPage(BasePage):
    # Locators
    LOGIN_ICON = (By.CSS_SELECTOR, "svg.t-svg.color-1")
    EMAIL_FIELD = (By.CSS_SELECTOR, "form.auth-top-nav-forms input[name='email']")
    PASSWORD_FIELD = (By.CSS_SELECTOR, "form.auth-top-nav-forms input[name='password']")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "form.auth-top-nav-forms button[type='submit']")
    PROFILE_BUTTON = (By.CSS_SELECTOR, "button.auth-top-nav-activator")
    LOGOUT_BUTTON = (By.XPATH, "//button[contains(@class,'t-btn') and normalize-space()='Выйти']")
    
    def click_login_icon(self):
        self.click(*self.LOGIN_ICON)
        return self
    
    def enter_email(self, email):
        self.send_keys(*self.EMAIL_FIELD, email)
        return self
    
    def enter_password(self, password):
        self.send_keys(*self.PASSWORD_FIELD, password)
        return self
    
    def submit_login(self):
        self.click(*self.LOGIN_BUTTON)
        print("Вход выполнен.")
        return self
    
    def login(self, email, password):
        self.click_login_icon()
        self.enter_email(email)
        self.enter_password(password)
        self.submit_login()
        return self
    
    def logout(self):
        try:
            print("Выполняю выход из аккаунта...")
            self.click(*self.PROFILE_BUTTON)
            time.sleep(1)
            self.click(*self.LOGOUT_BUTTON)
            print("Выход из аккаунта выполнен успешно.")
        except Exception as e:
            print(f"Ошибка при выходе из аккаунта: {e}")