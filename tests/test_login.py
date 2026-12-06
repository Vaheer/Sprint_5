from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

from data import TEST_USER_EMAIL, TEST_USER_PASSWORD
from locators import ForgotPasswordLocators, LoginPageLocators, MainPageLocators, RegisterPageLocators
from urls import BASE_URL, FORGOT_PASSWORD_URL, REGISTER_URL


class TestLogin:

    def _fill_and_submit_login_form(self, driver, wait):
        """Вспомогательный метод заполнения формы входа"""
        wait.until(EC.visibility_of_element_located(LoginPageLocators.EMAIL_INPUT)).send_keys(TEST_USER_EMAIL)
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(TEST_USER_PASSWORD)
        driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()

    def test_login_via_main_page_button(self, driver):
        driver.get(BASE_URL)
        wait = WebDriverWait(driver, 5)

        wait.until(EC.element_to_be_clickable(MainPageLocators.LOGIN_ACCOUNT_BUTTON)).click()
        self._fill_and_submit_login_form(driver, wait)

        order_btn = wait.until(EC.visibility_of_element_located(MainPageLocators.ORDER_BUTTON))
        assert order_btn.is_displayed()

    def test_login_via_personal_account_button(self, driver):
        driver.get(BASE_URL)
        wait = WebDriverWait(driver, 5)

        wait.until(EC.element_to_be_clickable(MainPageLocators.PERSONAL_ACCOUNT_BUTTON)).click()
        self._fill_and_submit_login_form(driver, wait)

        order_btn = wait.until(EC.visibility_of_element_located(MainPageLocators.ORDER_BUTTON))
        assert order_btn.is_displayed()

    def test_login_via_registration_form_link(self, driver):
        driver.get(REGISTER_URL)
        wait = WebDriverWait(driver, 5)

        wait.until(EC.element_to_be_clickable(RegisterPageLocators.LOGIN_LINK)).click()
        self._fill_and_submit_login_form(driver, wait)

        order_btn = wait.until(EC.visibility_of_element_located(MainPageLocators.ORDER_BUTTON))
        assert order_btn.is_displayed()

    def test_login_via_forgot_password_form_link(self, driver):
        driver.get(FORGOT_PASSWORD_URL)
        wait = WebDriverWait(driver, 5)

        wait.until(EC.element_to_be_clickable(ForgotPasswordLocators.LOGIN_LINK)).click()
        self._fill_and_submit_login_form(driver, wait)

        order_btn = wait.until(EC.visibility_of_element_located(MainPageLocators.ORDER_BUTTON))
        assert order_btn.is_displayed()