from pages.base_page import BasePage
from selenium.webdriver.common.by import By
import time

class BookingPage(BasePage):
    # Locators
    LAST_NAME_FIELD = (By.NAME, "lastName")
    MALE_GENDER_BUTTON = (By.XPATH, "//span[text()='Мужской']/parent::button")
    FIRST_NAME_FIELD = (By.NAME, "firstName")
    BIRTHDAY_FIELD = (By.NAME, "birthday")
    DOC_NUM_FIELD = (By.NAME, "docnum")
    DOC_EXPIRE_FIELD = (By.NAME, "docExpireDate")
    IPN_FIELD = (By.NAME, "ipn")
    DOC_TYPE_WRAPPER = (By.CSS_SELECTOR, ".t-passenger-doc-type")
    DOC_TYPE_OPTION = (By.XPATH, "//div[contains(@class, 't-list')]//button[contains(., 'Удостоверение')]")
    NO_BAGGAGE_OPTION = (By.XPATH, "//div[contains(text(), 'Без дополнительного багажа')]")
    CONFIRM_NO_BAGGAGE = (By.XPATH, "//button[contains(., 'без багажа')]")
    CONTINUE_BUTTON = (By.XPATH, "//button[contains(., 'Продолжить')]")
    SKIP_SEATS_BUTTON = (By.XPATH, "//button[contains(., 'без выбора мест')]")
    PAY_BUTTON = (By.XPATH, "//button[contains(., 'Перейти к оплате')]")
    
    def wait_for_booking_page(self):
        # Ожидание страницы бронирования
        self.wait.until(
            lambda d: len(d.window_handles) > 1 or d.find_elements(By.NAME, "lastName")
        )
        self.switch_to_new_window()
        self.find_element(*self.LAST_NAME_FIELD)
        time.sleep(2)
        return self
    
    def fill_passenger_data(self, passenger_data):
        # Пол
        self.click(*self.MALE_GENDER_BUTTON)
        
        # Заполнение текстовых полей
        fields_mapping = {
            "lastName": passenger_data["last_name"],
            "firstName": passenger_data["first_name"],
            "birthday": passenger_data["birthday"],
            "docnum": passenger_data["doc_num"],
            "docExpireDate": passenger_data["doc_expire"],
            "ipn": passenger_data["ipn"]
        }
        
        for field_name, value in fields_mapping.items():
            self.send_keys(By.NAME, field_name, value)
        
        return self
    
    def select_document_type(self):
        print("Выбираю тип документа...")
        try:
            doc_wrapper = self.find_element(*self.DOC_TYPE_WRAPPER)
            self.scroll_to_element(doc_wrapper)
            time.sleep(1)
            self.actions.move_to_element(doc_wrapper).click().perform()
            time.sleep(1.5)
            
            self.click(*self.DOC_TYPE_OPTION)
            print("Тип документа выбран.")
        except Exception as e:
            print(f"Ошибка выбора документа: {e}")
        return self
    
    def skip_additional_baggage(self):
        try:
            self.click(*self.NO_BAGGAGE_OPTION)
            self.click(*self.CONFIRM_NO_BAGGAGE)
        except:
            pass
        return self
    
    def click_continue(self):
        time.sleep(1)
        self.click(*self.CONTINUE_BUTTON)
        return self
    
    def skip_seat_selection(self):
        try:
            self.click(*self.SKIP_SEATS_BUTTON)
        except:
            pass
        return self
    
    def go_to_payment(self):
        self.click(*self.PAY_BUTTON)
        print("Скрипт дошел до оплаты!")
        return self
    
    def complete_booking(self, passenger_data):
        self.wait_for_booking_page()
        self.fill_passenger_data(passenger_data)
        self.select_document_type()
        self.skip_additional_baggage()
        self.click_continue()
        self.skip_seat_selection()
        self.go_to_payment()
        return self