from pages.base_page import BasePage
from selenium.webdriver.common.by import By
import urllib.parse

class GooglePage(BasePage):
    # Locators
    SEARCH_RESULT = (By.XPATH, "//a[contains(@class,'sVXRqc') and contains(@href,'tickets.kz')]")
    
    def open_google_search(self, query):
        encoded_query = urllib.parse.quote_plus(query)
        google_url = f"https://www.google.com/search?q={encoded_query}"
        self.driver.get(google_url)
        return self
    
    def click_tickets_search_result(self):
        self.click(*self.SEARCH_RESULT)
        print("Сайт tickets.kz найден через Google и открыт.")