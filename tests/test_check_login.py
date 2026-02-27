import pytest
import helpers
import urls  
from locators import Locators
from selenium.webdriver.support import expected_conditions as EC

class TestStellarBurgers:
    def test_login(self, driver, logged_user):
        helpers.wait_for_element_located(driver, locator=Locators.PERSONAL_ACCOUNT, time=17, condition=EC.element_to_be_clickable).click()
        helpers.wait_for_element_located(driver, locator=Locators.LOGOUT_BUTTON, time=17)
        assert driver.current_url == urls.PROFILE_PAGE