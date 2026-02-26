import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

from locators import Locators
from data_generator import generate_email, generate_password 

class TestStellarBurgers:

    def test_registration_new_user(self, driver):
        email = generate_email()
        password = generate_password()
        name = "Ivan"

        # 1. Переход к регистрации через главную
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable(Locators.LOGIN_IN_ACCOUNT)).click()
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable(Locators.REGISTRATION_BUTTON_ON_LOGIN_PAGE)).click()

        # 2. Заполнение полей регистрации
        driver.find_element(*Locators.REGISTRATION_NAME_INPUT).send_keys(name)
        driver.find_element(*Locators.REGISTRATION_EMAIL_INPUT).send_keys(email)
        driver.find_element(*Locators.REGISTRATION_PASSWORD_INPUT).send_keys(password)
        driver.find_element(*Locators.REGISTRATION_BUTTON).click()

        # 3. Ждем перехода на страницу логина после успешной регистрации
        WebDriverWait(driver, 10).until(EC.url_contains("/login"))

        # 4. Ввод данных для входа (логин после регистрации)
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(Locators.LOGIN_EMAIL_INPUT)).send_keys(email)
        driver.find_element(*Locators.LOGIN_PASSWORD_INPUT).send_keys(password)
        driver.find_element(*Locators.LOGIN_BUTTON).click()

        # 5. Проверка успешного входа (появления кнопки заказа)
        WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.XPATH, ".//button[text()='Оформить заказ']"))
        )
        
        # 6. Переход в Личный кабинет и проверка кнопки "Выход"
        driver.find_element(*Locators.PERSONAL_ACCOUNT).click()
        WebDriverWait(driver, 10).until(EC.url_contains("/account/profile"))
        
        assert WebDriverWait(driver, 10).until(EC.visibility_of_element_located(Locators.LOGOUT_BUTTON)).is_displayed()

    def test_registration_invalid_password(self, driver):
        email = generate_email()
        
        # Переход к регистрации
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable(Locators.LOGIN_IN_ACCOUNT)).click()
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable(Locators.REGISTRATION_BUTTON_ON_LOGIN_PAGE)).click()
        
        # Ввод данных с коротким паролем (5 символов)
        driver.find_element(*Locators.REGISTRATION_NAME_INPUT).send_keys("Ivan")
        driver.find_element(*Locators.REGISTRATION_EMAIL_INPUT).send_keys(email)
        driver.find_element(*Locators.REGISTRATION_PASSWORD_INPUT).send_keys("12345")
        driver.find_element(*Locators.REGISTRATION_BUTTON).click()
        
        # Проверка сообщения об ошибке
        error_msg = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(Locators.ERROR_MESSAGE))
        assert error_msg.text == "Некорректный пароль"
