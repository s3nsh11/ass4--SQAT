from selenium import webdriver
from selenium.webdriver.chrome.service import Service

from pages.google_page import GooglePage
from pages.login_page import LoginPage
from pages.booking_page import BookingPage
from pages.home_page import HomePage

service = Service("chromedriver.exe")
driver = webdriver.Chrome(service=service)
driver.maximize_window()

try:
    google = GooglePage(driver)
    login = LoginPage(driver)
    booking = BookingPage(driver)
    home = HomePage(driver)

    google.search_and_open_tickets()
    login.login("bolatkannn@gmail.com", "969061Aa@")
    booking.search_flight()
    home.logout()

finally:
    driver.quit()
