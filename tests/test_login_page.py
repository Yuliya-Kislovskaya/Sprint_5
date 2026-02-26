import pytest
from selenium.webdriver.support import expected_conditions as EC
import conftest
import constants
from locators import Locators

class TestStellarBurgers:

    def login_user(self, driver):
        """Вспомогательный метод для заполнения данных и входа"""
        
        conftest.wait_for_element_located(driver, time=7, locator=Locators.LOGIN_EMAIL_INPUT, condition=EC.visibility_of_element_located)
        driver.find_element(*Locators.LOGIN_EMAIL_INPUT).send_keys(constants.EMAIL_FOR_LOGIN)
        driver.find_element(*Locators.LOGIN_PASSWORD_INPUT).send_keys(constants.PASSWORD_FOR_LOGIN)
        driver.find_element(*Locators.LOGIN_BUTTON).click()

    def check_auth_success(self, driver):
        """Вспомогательный метод для проверки успешной авторизации через ЛК"""
        conftest.wait_for_element_located(driver, time=10, locator=Locators.PERSONAL_ACCOUNT, condition=EC.element_to_be_clickable)
        driver.find_element(*Locators.PERSONAL_ACCOUNT).click()
        return conftest.wait_for_element_located(driver, time=17, locator=Locators.LOGOUT_BUTTON, condition=EC.visibility_of_element_located)

    def test_login_from_personal_account_button(self, driver):
        """Вход через кнопку «Личный кабинет» на главной"""
        conftest.wait_for_element_located(driver, time=7, locator=Locators.PERSONAL_ACCOUNT, condition=EC.element_to_be_clickable)
        driver.find_element(*Locators.PERSONAL_ACCOUNT).click()
        
        self.login_user(driver)
        assert self.check_auth_success(driver)

    def test_login_from_main_page_button(self, driver):
        """Вход по кнопке «Войти в аккаунт» на главной"""
        conftest.wait_for_element_located(driver, time=7, locator=Locators.LOGIN_IN_ACCOUNT, condition=EC.element_to_be_clickable)
        driver.find_element(*Locators.LOGIN_IN_ACCOUNT).click()
        
        self.login_user(driver)
        assert self.check_auth_success(driver)

    def test_login_from_registration_page(self, driver):
        """Вход через кнопку «Войти» на странице регистрации"""
        conftest.wait_for_element_located(driver, time=7, locator=Locators.LOGIN_IN_ACCOUNT, condition=EC.element_to_be_clickable)
        driver.find_element(*Locators.LOGIN_IN_ACCOUNT).click()
        
        conftest.wait_for_element_located(driver, time=7, locator=Locators.REGISTRATION_BUTTON_ON_LOGIN_PAGE, condition=EC.element_to_be_clickable)
        driver.find_element(*Locators.REGISTRATION_BUTTON_ON_LOGIN_PAGE).click()
        
        conftest.wait_for_element_located(driver, time=7, locator=Locators.LOGIN_BUTTON_ON_PAGES, condition=EC.element_to_be_clickable)
        driver.find_element(*Locators.LOGIN_BUTTON_ON_PAGES).click()
        
        self.login_user(driver)
        assert self.check_auth_success(driver)

    def test_login_from_forgot_password_page(self, driver):
        """Вход через кнопку «Войти» на странице восстановления пароля"""
        conftest.wait_for_element_located(driver, time=7, locator=Locators.LOGIN_IN_ACCOUNT, condition=EC.element_to_be_clickable)
        driver.find_element(*Locators.LOGIN_IN_ACCOUNT).click()
        
        conftest.wait_for_element_located(driver, time=7, locator=Locators.RESTORE_PASSWORD_BUTTON, condition=EC.element_to_be_clickable)
        driver.find_element(*Locators.RESTORE_PASSWORD_BUTTON).click()
        
        conftest.wait_for_element_located(driver, time=7, locator=Locators.LOGIN_BUTTON_ON_PAGES, condition=EC.element_to_be_clickable)
        driver.find_element(*Locators.LOGIN_BUTTON_ON_PAGES).click()
        
        self.login_user(driver)
        assert self.check_auth_success(driver)