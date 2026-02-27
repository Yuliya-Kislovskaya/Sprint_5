import pytest
from selenium.webdriver.support import expected_conditions as EC
import helpers
from locators import Locators

class TestStellarBurgers:

    @pytest.mark.parametrize("locator", [Locators.BULKI_BUTTON, Locators.SAUCE_BUTTON, Locators.FILLING_BUTTON])
    def test_constructor_tabs(self, driver, locator):
        if locator == Locators.BULKI_BUTTON:
            helpers.wait_for_element_located(driver, Locators.SAUCE_BUTTON, 5, EC.element_to_be_clickable)
            driver.find_element(*Locators.SAUCE_BUTTON).click()
               
        helpers.wait_for_element_located(driver, locator, 5, EC.element_to_be_clickable)
        driver.find_element(*locator).click()
        
        tab_class = driver.find_element(*locator).get_attribute('class')
        assert 'tab_tab_type_current' in tab_class