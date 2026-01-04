import pytest
from utils.config import Config

class TestTicketBooking:
    def test_complete_booking_flow(self, setup_pages):
        pages = setup_pages
        driver = pages["google"].driver
        
        try:
            # 1. Поиск tickets.kz через Google
            pages["google"].open_google_search("tickets.kz") \
                          .click_tickets_search_result()
            
            # 2. Логин на сайте
            pages["login"].login(Config.EMAIL, Config.PASSWORD)
            
            # 3. Поиск рейса
            pages["home"].search_for_flights("Алматы")
            
            # 4. Заполнение данных бронирования
            pages["booking"].complete_booking(Config.PASSENGER_DATA)
            
            # 5. Выход из аккаунта
            pages["login"].logout()
            
            print("\nТест успешно завершен!")
            
        except Exception as e:
            print(f"Ошибка в тесте: {e}")
            raise
        
        finally:
            input("\nНажмите Enter для закрытия...")
