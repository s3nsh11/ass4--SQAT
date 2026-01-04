from pages.base_page import BasePage
from selenium.webdriver.common.by import By

class HomePage(BasePage):
    # Locators
    ARRIVAL_FIELD = (By.NAME, "autocomplete-avia-arrival")
    ALMATY_OPTION = (By.XPATH, "//span[text()='Алматы']")
    DATE_BUTTON = (By.XPATH, "//button[contains(@class,'search-form-calendar-cell') and contains(., '25')]")
    FIND_BUTTON = (By.CSS_SELECTOR, "button.t-btn.preset-1")
    
    def set_arrival_city(self, city_name="Алматы"):
        self.click(*self.ARRIVAL_FIELD)
        self.click(*self.ALMATY_OPTION)
        return self
    
    def select_date(self):
        self.click(*self.DATE_BUTTON)
        return self
    
    def search_flights(self):
        self.click(*self.FIND_BUTTON)
        print("\n[!] ВНИМАНИЕ: Выберите рейс и нажмите 'Бронировать'...")
        return self
    
    def search_for_flights(self, city="Алматы"):
        self.set_arrival_city(city)
        self.select_date()
        self.search_flights()
        return self