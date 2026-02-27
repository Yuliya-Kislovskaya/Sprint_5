from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import Locators
import constants


def wait_for_element_located(driver, locator, time=10, condition=EC.visibility_of_element_located):
    return WebDriverWait(driver, time).until(condition(locator))

def login_user(driver):
    wait_for_element_located(driver, locator=Locators.LOGIN_EMAIL_INPUT)
    driver.find_element(*Locators.LOGIN_EMAIL_INPUT).send_keys(constants.EMAIL_FOR_LOGIN)
    driver.find_element(*Locators.LOGIN_PASSWORD_INPUT).send_keys(constants.PASSWORD_FOR_LOGIN)
    driver.find_element(*Locators.LOGIN_BUTTON).click()

def check_auth_success(driver):
    wait_for_element_located(driver, locator=Locators.PERSONAL_ACCOUNT, condition=EC.element_to_be_clickable)
    driver.find_element(*Locators.PERSONAL_ACCOUNT).click()
    return wait_for_element_located(driver, locator=Locators.LOGOUT_BUTTON)