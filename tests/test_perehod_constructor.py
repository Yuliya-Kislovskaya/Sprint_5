import pytest
import helpers
from locators import Locators
from selenium.webdriver.support import expected_conditions as EC

class TestNavigation:

    def test_transition_from_profile_to_constructor_by_logo(self, driver):
        """Переход из личного кабинета в конструктор по клику на логотип"""
        # Переходим в Личный кабинет
        helpers.wait_for_element_located(driver, Locators.PERSONAL_ACCOUNT, condition=EC.element_to_be_clickable).click()
        
        # Кликаем на логотип Stellar Burgers
        helpers.wait_for_element_located(driver, Locators.LOGO_STELLAR_BURGERS, condition=EC.element_to_be_clickable).click()
        
        # Проверяем, что вернулись в конструктор (виден заголовок "Соберите бургер")
        assert helpers.wait_for_element_located(driver, Locators.CREATE_BURGER).is_displayed()

    def test_transition_from_profile_to_constructor_by_button(self, driver):
        """Переход из личного кабинета в конструктор по клику на кнопку 'Конструктор'"""
        # Переходим в Личный кабинет
        helpers.wait_for_element_located(driver, Locators.PERSONAL_ACCOUNT, condition=EC.element_to_be_clickable).click()
        
        # Кликаем на кнопку "Конструктор"
        helpers.wait_for_element_located(driver, Locators.CONSTRUCTOR_BUTTON, condition=EC.element_to_be_clickable).click()
        
        # Проверяем, что вернулись в конструктор
        assert helpers.wait_for_element_located(driver, Locators.CREATE_BURGER).is_displayed()

        

