import pytest
import helpers
import urls
import constants
from locators import Locators
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from data_generator import generate_email, generate_password 

class TestStellarBurgers:

    def test_registration_new_user(self, driver):
        email = generate_email()
        password = generate_password()
        name = constants.NAME_FOR_REGISTRATION

        # 1. Переход к регистрации через главную
        helpers.wait_for_element_located(driver, Locators.LOGIN_IN_ACCOUNT, condition=EC.element_to_be_clickable).click()
        helpers.wait_for_element_located(driver, Locators.REGISTRATION_BUTTON_ON_LOGIN_PAGE, condition=EC.element_to_be_clickable).click()

        # 2. Заполнение полей регистрации
        driver.find_element(*Locators.REGISTRATION_NAME_INPUT).send_keys(name)
        driver.find_element(*Locators.REGISTRATION_EMAIL_INPUT).send_keys(email)
        driver.find_element(*Locators.REGISTRATION_PASSWORD_INPUT).send_keys(password)
        driver.find_element(*Locators.REGISTRATION_BUTTON).click()

        # 3. Ждем перехода на страницу логина 
        WebDriverWait(driver, 10).until(EC.url_contains(urls.LOGIN_PAGE))

        # 4. Ввод данных для входа
        helpers.wait_for_element_located(driver, Locators.LOGIN_EMAIL_INPUT).send_keys(email)
        driver.find_element(*Locators.LOGIN_PASSWORD_INPUT).send_keys(password)
        driver.find_element(*Locators.LOGIN_BUTTON).click()

        # 5. Проверка успешного входа (появления кнопки заказа)
        assert helpers.wait_for_element_located(driver, Locators.ORDER_BUTTON, time=15).is_displayed()
        
        # 6. Переход в Личный кабинет и проверка URL 
        driver.find_element(*Locators.PERSONAL_ACCOUNT).click()
        WebDriverWait(driver, 10).until(EC.url_contains(urls.PROFILE_PAGE))
        
        assert helpers.wait_for_element_located(driver, Locators.LOGOUT_BUTTON).is_displayed()

    def test_registration_invalid_password(self, driver):
        email = generate_email()
        
        # Переход к регистрации
        helpers.wait_for_element_located(driver, Locators.LOGIN_IN_ACCOUNT, condition=EC.element_to_be_clickable).click()
        helpers.wait_for_element_located(driver, Locators.REGISTRATION_BUTTON_ON_LOGIN_PAGE, condition=EC.element_to_be_clickable).click()
        
        # Ввод данных с коротким паролем 
        driver.find_element(*Locators.REGISTRATION_NAME_INPUT).send_keys(constants.NAME_FOR_REGISTRATION)
        driver.find_element(*Locators.REGISTRATION_EMAIL_INPUT).send_keys(email)
        driver.find_element(*Locators.REGISTRATION_PASSWORD_INPUT).send_keys("12345")
        driver.find_element(*Locators.REGISTRATION_BUTTON).click()
        
        error_msg = helpers.wait_for_element_located(driver, Locators.ERROR_MESSAGE)
        assert error_msg.text == "Некорректный пароль"

