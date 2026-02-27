import pytest
import helpers
import urls  
from locators import Locators
from selenium.webdriver.support import expected_conditions as EC

class TestStellarBurgers:
    def test_logout_button(self, driver, logged_user):
        """Проверка выхода из аккаунта по кнопке «Выход»"""
        
        helpers.wait_for_element_located(driver, locator=Locators.LOGOUT_BUTTON, time=7, condition=EC.element_to_be_clickable).click()
        helpers.wait_for_element_located(driver, locator=Locators.LOGIN_BUTTON, time=7)
        assert driver.current_url == urls.LOGIN_PAGE