import pytest
import helpers
from locators import Locators
from selenium.webdriver.support import expected_conditions as EC

class TestStellarBurgers:

    def test_login_from_personal_account_button(self, driver):
        """Вход через кнопку «Личный кабинет» на главной"""
        helpers.wait_for_element_located(driver, Locators.PERSONAL_ACCOUNT, condition=EC.element_to_be_clickable)
        driver.find_element(*Locators.PERSONAL_ACCOUNT).click()
        
        helpers.login_user(driver)
        assert helpers.check_auth_success(driver)

    def test_login_from_main_page_button(self, driver):
        """Вход по кнопке «Войти в аккаунт» на главной"""
        helpers.wait_for_element_located(driver, Locators.LOGIN_IN_ACCOUNT, condition=EC.element_to_be_clickable)
        driver.find_element(*Locators.LOGIN_IN_ACCOUNT).click()
        
        helpers.login_user(driver)
        assert helpers.check_auth_success(driver)

    def test_login_from_registration_page(self, driver):
        """Вход через кнопку «Войти» на странице регистрации"""
        helpers.wait_for_element_located(driver, Locators.LOGIN_IN_ACCOUNT, condition=EC.element_to_be_clickable)
        driver.find_element(*Locators.LOGIN_IN_ACCOUNT).click()
        
        helpers.wait_for_element_located(driver, Locators.REGISTRATION_BUTTON_ON_LOGIN_PAGE, condition=EC.element_to_be_clickable)
        driver.find_element(*Locators.REGISTRATION_BUTTON_ON_LOGIN_PAGE).click()
        
        helpers.wait_for_element_located(driver, Locators.LOGIN_BUTTON_ON_PAGES, condition=EC.element_to_be_clickable)
        driver.find_element(*Locators.LOGIN_BUTTON_ON_PAGES).click()
        
        helpers.login_user(driver)
        assert helpers.check_auth_success(driver)

    def test_login_from_forgot_password_page(self, driver):
        """Вход через кнопку «Войти» на странице восстановления пароля"""
        helpers.wait_for_element_located(driver, Locators.LOGIN_IN_ACCOUNT, condition=EC.element_to_be_clickable)
        driver.find_element(*Locators.LOGIN_IN_ACCOUNT).click()
        
        helpers.wait_for_element_located(driver, Locators.RESTORE_PASSWORD_BUTTON, condition=EC.element_to_be_clickable)
        driver.find_element(*Locators.RESTORE_PASSWORD_BUTTON).click()
        
        helpers.wait_for_element_located(driver, Locators.LOGIN_BUTTON_ON_PAGES, condition=EC.element_to_be_clickable)
        driver.find_element(*Locators.LOGIN_BUTTON_ON_PAGES).click()
        
        helpers.login_user(driver)
        assert helpers.check_auth_success(driver)