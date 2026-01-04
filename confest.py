import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from utils.config import Config

@pytest.fixture(scope="function")
def driver():
    service = Service(Config.DRIVER_PATH)
    driver = webdriver.Chrome(service=service)
    driver.maximize_window()
    yield driver
    driver.quit()

@pytest.fixture(scope="function")
def setup_pages(driver):
    from pages.google_page import GooglePage
    from pages.login_page import LoginPage
    from pages.home_page import HomePage
    from pages.booking_page import BookingPage
    
    return {
        "google": GooglePage(driver),
        "login": LoginPage(driver),
        "home": HomePage(driver),
        "booking": BookingPage(driver)
    }