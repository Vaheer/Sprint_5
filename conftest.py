import pytest
from selenium import webdriver


@pytest.fixture
def driver():
    # Запускаем Google Chrome перед каждым тестом
    browser = webdriver.Chrome()
    browser.maximize_window()
    yield browser
    # Гарантированно закрываем браузер после завершения теста
    browser.quit()