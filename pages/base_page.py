from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
import time

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)
        self.actions = ActionChains(driver)
    
    def find_element(self, by, value):
        return self.wait.until(EC.presence_of_element_located((by, value)))
    
    def find_clickable_element(self, by, value):
        return self.wait.until(EC.element_to_be_clickable((by, value)))
    
    def click(self, by, value):
        element = self.find_clickable_element(by, value)
        self.driver.execute_script("arguments[0].click();", element)
    
    def send_keys(self, by, value, text, clear_with_ctrl_a=True):
        element = self.find_clickable_element(by, value)
        element.click()
        
        if clear_with_ctrl_a:
            element.send_keys(Keys.CONTROL + "a")
            element.send_keys(Keys.BACKSPACE)
        
        if by == "name" and value == "ipn":
            for digit in text:
                element.send_keys(digit)
                time.sleep(0.05)
        else:
            element.send_keys(text)
        
        element.send_keys(Keys.TAB)
        time.sleep(0.2)
    
    def switch_to_new_window(self):
        if len(self.driver.window_handles) > 1:
            self.driver.switch_to.window(self.driver.window_handles[-1])
    
    def scroll_to_element(self, element):
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)