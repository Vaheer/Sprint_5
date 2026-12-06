from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

from data import TEST_USER_NAME, generate_email, generate_password
from locators import LoginPageLocators, RegisterPageLocators
from urls import LOGIN_URL, REGISTER_URL


class TestRegistration:

    def test_successful_registration_redirects_to_login(self, driver):
        driver.get(REGISTER_URL)
        wait = WebDriverWait(driver, 5)

        email = generate_email()
        password = generate_password(6)

        wait.until(EC.visibility_of_element_located(RegisterPageLocators.NAME_INPUT)).send_keys(TEST_USER_NAME)
        driver.find_element(*RegisterPageLocators.EMAIL_INPUT).send_keys(email)
        driver.find_element(*RegisterPageLocators.PASSWORD_INPUT).send_keys(password)
        driver.find_element(*RegisterPageLocators.REGISTER_BUTTON).click()

        wait.until(EC.visibility_of_element_located(LoginPageLocators.LOGIN_BUTTON))
        assert driver.current_url == LOGIN_URL

    def test_registration_short_password_shows_error(self, driver):
        driver.get(REGISTER_URL)
        wait = WebDriverWait(driver, 5)

        email = generate_email()
        short_password = generate_password(5)  # Меньше 6 символов

        wait.until(EC.visibility_of_element_located(RegisterPageLocators.NAME_INPUT)).send_keys(TEST_USER_NAME)
        driver.find_element(*RegisterPageLocators.EMAIL_INPUT).send_keys(email)
        driver.find_element(*RegisterPageLocators.PASSWORD_INPUT).send_keys(short_password)
        driver.find_element(*RegisterPageLocators.REGISTER_BUTTON).click()

        error = wait.until(EC.visibility_of_element_located(RegisterPageLocators.PASSWORD_ERROR))
        assert error.is_displayed()