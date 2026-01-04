from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

class HomePage:
    def __init__(self, driver):
        self.driver = driver

    def logout(self):
        profile_btn = WebDriverWait(self.driver, 15).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "button.auth-top-nav-activator"))
        )
        profile_btn.click()
        time.sleep(1)

        logout_btn = WebDriverWait(self.driver, 15).until(
            EC.element_to_be_clickable((
                By.XPATH,
                "//button[contains(@class,'t-btn') and normalize-space()='Выйти']"
            ))
        )
        logout_btn.click()
