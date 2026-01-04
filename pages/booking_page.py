from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BookingPage:
    def __init__(self, driver):
        self.driver = driver

    def search_flight(self):
        arrival = WebDriverWait(self.driver, 20).until(
            EC.element_to_be_clickable((By.NAME, "autocomplete-avia-arrival"))
        )
        arrival.click()

        almaty = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//span[text()='Алматы']"))
        )
        almaty.click()

        date = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((
                By.XPATH,
                "//button[contains(@class,'search-form-calendar-cell') and contains(., '25')]"
            ))
        )
        date.click()

        find_btn = self.driver.find_element(By.CSS_SELECTOR, "button.t-btn.preset-1")
        find_btn.click()
