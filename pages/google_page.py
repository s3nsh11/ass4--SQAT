import urllib.parse
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class GooglePage:
    def __init__(self, driver):
        self.driver = driver

    def search_and_open_tickets(self):
        query = urllib.parse.quote_plus("tickets.kz")
        self.driver.get(f"https://www.google.com/search?q={query}")

        tickets_link = WebDriverWait(self.driver, 20).until(
            EC.element_to_be_clickable((
                By.XPATH,
                "//a[contains(@class,'sVXRqc') and contains(@href,'tickets.kz')]"
            ))
        )

        self.driver.execute_script("arguments[0].click();", tickets_link)
