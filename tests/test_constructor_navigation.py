import pytest
from selenium.webdriver.support import expected_conditions as EC
import conftest
from locators import Locators

class TestStellarBurgers:
    def test_button_bread(self, driver):
        # Переходим на соусы, чтобы "разбудить" вкладку булок
        conftest.wait_for_element_located(driver, time=5, locator=Locators.SAUCE_BUTTON, condition=EC.element_to_be_clickable)
        driver.find_element(*Locators.SAUCE_BUTTON).click()
        
        # Возвращаемся на булки
        driver.find_element(*Locators.BULKI_BUTTON).click()
        # Проверяем наличие класса активной вкладки
        assert 'tab_tab_type_current' in driver.find_element(*Locators.BULKI_BUTTON).get_attribute('class')

    def test_button_sauces(self, driver):
        # Кликаем на соусы
        conftest.wait_for_element_located(driver, time=5, locator=Locators.SAUCE_BUTTON, condition=EC.element_to_be_clickable)
        driver.find_element(*Locators.SAUCE_BUTTON).click()
        assert 'tab_tab_type_current' in driver.find_element(*Locators.SAUCE_BUTTON).get_attribute('class')

    def test_button_filling(self, driver):
        # Кликаем на начинки
        conftest.wait_for_element_located(driver, time=5, locator=Locators.FILLING_BUTTON, condition=EC.element_to_be_clickable)
        driver.find_element(*Locators.FILLING_BUTTON).click()
        assert 'tab_tab_type_current' in driver.find_element(*Locators.FILLING_BUTTON).get_attribute('class')
