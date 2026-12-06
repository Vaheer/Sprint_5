from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

from data import TEST_USER_EMAIL, TEST_USER_PASSWORD
from locators import LoginPageLocators, MainPageLocators, ProfilePageLocators
from urls import BASE_URL, LOGIN_URL, PROFILE_URL


class TestProfile:

    def _login(self, driver, wait):
        """Вспомогательный метод авторизации перед проверкой профиля"""
        driver.get(LOGIN_URL)
        wait.until(EC.visibility_of_element_located(LoginPageLocators.EMAIL_INPUT)).send_keys(TEST_USER_EMAIL)
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(TEST_USER_PASSWORD)
        driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()
        wait.until(EC.visibility_of_element_located(MainPageLocators.ORDER_BUTTON))

    def test_navigate_to_personal_account(self, driver):
        wait = WebDriverWait(driver, 5)
        self._login(driver, wait)

        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        wait.until(EC.visibility_of_element_located(ProfilePageLocators.PROFILE_LINK))

        assert driver.current_url == PROFILE_URL

    def test_navigate_from_profile_to_constructor_button(self, driver):
        wait = WebDriverWait(driver, 5)
        self._login(driver, wait)

        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        wait.until(EC.element_to_be_clickable(MainPageLocators.CONSTRUCTOR_BUTTON)).click()
        wait.until(EC.visibility_of_element_located(MainPageLocators.ORDER_BUTTON))

        assert driver.current_url == f'{BASE_URL}/'

    def test_navigate_from_profile_via_logo(self, driver):
        wait = WebDriverWait(driver, 5)
        self._login(driver, wait)

        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        wait.until(EC.element_to_be_clickable(MainPageLocators.LOGO_LINK)).click()
        wait.until(EC.visibility_of_element_located(MainPageLocators.ORDER_BUTTON))

        assert driver.current_url == f'{BASE_URL}/'

    def test_logout_from_personal_account(self, driver):
        wait = WebDriverWait(driver, 5)
        self._login(driver, wait)

        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        wait.until(EC.element_to_be_clickable(ProfilePageLocators.LOGOUT_BUTTON)).click()
        wait.until(EC.visibility_of_element_located(LoginPageLocators.LOGIN_BUTTON))

        assert driver.current_url == LOGIN_URL