import pytest
from selenium import webdriver
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

from data import TEST_USER_EMAIL, TEST_USER_NAME, TEST_USER_PASSWORD
from locators import LoginPageLocators, RegisterPageLocators
from urls import REGISTER_URL


@pytest.fixture(scope='session', autouse=True)
def ensure_test_user():
    """Гарантирует, что постоянный тестовый аккаунт зарегистрирован в сервисе"""
    browser = webdriver.Chrome()
    browser.get(REGISTER_URL)
    wait = WebDriverWait(browser, 3)

    wait.until(EC.visibility_of_element_located(RegisterPageLocators.NAME_INPUT)).send_keys(TEST_USER_NAME)
    browser.find_element(*RegisterPageLocators.EMAIL_INPUT).send_keys(TEST_USER_EMAIL)
    browser.find_element(*RegisterPageLocators.PASSWORD_INPUT).send_keys(TEST_USER_PASSWORD)
    browser.find_element(*RegisterPageLocators.REGISTER_BUTTON).click()

    try:
        wait.until(EC.visibility_of_element_located(LoginPageLocators.LOGIN_BUTTON))
    except TimeoutException:
        # Пользователь уже зарегистрирован ранее
        pass
    finally:
        browser.quit()


@pytest.fixture
def driver():
    # Запускаем Google Chrome перед каждым тестом
    browser = webdriver.Chrome()
    browser.maximize_window()
    yield browser
    # Гарантированно закрываем браузер после завершения теста
    browser.quit()