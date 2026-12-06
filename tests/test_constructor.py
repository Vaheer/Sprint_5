from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

from locators import MainPageLocators
from urls import BASE_URL


class TestConstructor:

    def test_switch_to_sauces_tab(self, driver):
        driver.get(BASE_URL)
        wait = WebDriverWait(driver, 5)

        sauces_tab = wait.until(EC.element_to_be_clickable(MainPageLocators.SAUCES_TAB))
        sauces_tab.click()
        wait.until(lambda d: 'tab_tab_type_current' in sauces_tab.get_attribute('class'))

        assert 'tab_tab_type_current' in sauces_tab.get_attribute('class')

    def test_switch_to_fillings_tab(self, driver):
        driver.get(BASE_URL)
        wait = WebDriverWait(driver, 5)

        fillings_tab = wait.until(EC.element_to_be_clickable(MainPageLocators.FILLINGS_TAB))
        fillings_tab.click()
        wait.until(lambda d: 'tab_tab_type_current' in fillings_tab.get_attribute('class'))

        assert 'tab_tab_type_current' in fillings_tab.get_attribute('class')

    def test_switch_to_buns_tab(self, driver):
        driver.get(BASE_URL)
        wait = WebDriverWait(driver, 5)

        # Сначала переключаемся на «Соусы» и ждём завершения скролла, т.к. «Булки» выбраны по умолчанию
        sauces_tab = wait.until(EC.element_to_be_clickable(MainPageLocators.SAUCES_TAB))
        sauces_tab.click()
        wait.until(lambda d: 'tab_tab_type_current' in sauces_tab.get_attribute('class'))

        buns_tab = wait.until(EC.element_to_be_clickable(MainPageLocators.BUNS_TAB))
        buns_tab.click()
        wait.until(lambda d: 'tab_tab_type_current' in buns_tab.get_attribute('class'))

        assert 'tab_tab_type_current' in buns_tab.get_attribute('class')