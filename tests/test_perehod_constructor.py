
import pytest
from selenium.webdriver.support import expected_conditions as EC
import conftest
from locators import Locators

class TestNavigation:

    def test_transition_from_profile_to_constructor_by_logo(self, driver):
        """Переход из личного кабинета в конструктор по клику на логотип"""
        # Сначала заходим в Личный кабинет (или на страницу входа)
        conftest.wait_for_element_located(driver, time=5, locator=Locators.PERSONAL_ACCOUNT, condition=EC.element_to_be_clickable)
        driver.find_element(*Locators.PERSONAL_ACCOUNT).click()
        
        # Кликаем на логотип Stellar Burgers
        conftest.wait_for_element_located(driver, time=5, locator=Locators.LOGO_STELLAR_BURGERS, condition=EC.element_to_be_clickable)
        driver.find_element(*Locators.LOGO_STELLAR_BURGERS).click()
        
        # Проверяем, что вернулись в конструктор (виден заголовок "Соберите бургер")
        assert conftest.wait_for_element_located(driver, time=5, locator=Locators.CREATE_BURGER, condition=EC.visibility_of_element_located)

    def test_transition_from_profile_to_constructor_by_button(self, driver):
        """Переход из личного кабинета в конструктор по клику на кнопку 'Конструктор'"""
        # Сначала заходим в Личный кабинет
        conftest.wait_for_element_located(driver, time=5, locator=Locators.PERSONAL_ACCOUNT, condition=EC.element_to_be_clickable)
        driver.find_element(*Locators.PERSONAL_ACCOUNT).click()
        
        # Кликаем на кнопку "Конструктор"
        conftest.wait_for_element_located(driver, time=5, locator=Locators.CONSTRUCTOR_BUTTON, condition=EC.element_to_be_clickable)
        driver.find_element(*Locators.CONSTRUCTOR_BUTTON).click()
        
        # Проверяем, что вернулись в конструктор
        assert conftest.wait_for_element_located(driver, time=5, locator=Locators.CREATE_BURGER, condition=EC.visibility_of_element_located)

