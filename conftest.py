import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import urls
import constants
import helpers
from locators import Locators

@pytest.fixture
def driver():
    chrome_options = Options()
    chrome_options.add_argument("--start-fullscreen")
    browser = webdriver.Chrome(options=chrome_options)
    browser.get(urls.BASE_URL)
    yield browser
    browser.quit()

@pytest.fixture
def logged_user(driver):
    driver.get(urls.LOGIN_PAGE)
    helpers.login_user(driver) 
    
    helpers.wait_for_element_located(driver, Locators.PERSONAL_ACCOUNT)
    driver.find_element(*Locators.PERSONAL_ACCOUNT).click()
    return driver