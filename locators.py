from selenium.webdriver.common.by import By


class MainPageLocators:
    # Кнопка «Войти в аккаунт» на главной странице
    LOGIN_ACCOUNT_BUTTON = (By.XPATH, "//button[text()='Войти в аккаунт']")
    # Кнопка «Личный Кабинет» в шапке сайта
    PERSONAL_ACCOUNT_BUTTON = (By.XPATH, "//a[@href='/account']")
    # Кнопка «Конструктор» в шапке сайта
    CONSTRUCTOR_BUTTON = (By.XPATH, "//a[@href='/']")
    # Логотип Stellar Burgers в шапке сайта
    LOGO_LINK = (By.XPATH, "//div[contains(@class, 'AppHeader_header__logo')]/a")
    # Кнопка «Оформить заказ» (видна только авторизованному пользователю)
    ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")

    # Вкладка «Булки» в конструкторе
    BUNS_TAB = (By.XPATH, "//span[text()='Булки']/parent::div")
    # Вкладка «Соусы» в конструкторе
    SAUCES_TAB = (By.XPATH, "//span[text()='Соусы']/parent::div")
    # Вкладка «Начинки» в конструкторе
    FILLINGS_TAB = (By.XPATH, "//span[text()='Начинки']/parent::div")


class RegisterPageLocators:
    # Поле ввода «Имя»
    NAME_INPUT = (By.XPATH, "//label[text()='Имя']/parent::div/input")
    # Поле ввода «Email»
    EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/parent::div/input")
    # Поле ввода «Пароль»
    PASSWORD_INPUT = (By.XPATH, "//label[text()='Пароль']/parent::div/input")
    # Кнопка «Зарегистрироваться»
    REGISTER_BUTTON = (By.XPATH, "//button[text()='Зарегистрироваться']")
    # Сообщение об ошибке «Некорректный пароль»
    PASSWORD_ERROR = (By.XPATH, "//p[text()='Некорректный пароль']")
    # Ссылка «Войти» внизу формы регистрации
    LOGIN_LINK = (By.XPATH, "//a[text()='Войти']")


class LoginPageLocators:
    # Поле ввода «Email» на странице входа
    EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/parent::div/input")
    # Поле ввода «Пароль» на странице входа
    PASSWORD_INPUT = (By.XPATH, "//label[text()='Пароль']/parent::div/input")
    # Кнопка «Войти»
    LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти']")


class ForgotPasswordLocators:
    # Ссылка «Войти» на странице восстановления пароля
    LOGIN_LINK = (By.XPATH, "//a[text()='Войти']")


class ProfilePageLocators:
    # Ссылка «Профиль» в меню личного кабинета
    PROFILE_LINK = (By.XPATH, "//a[text()='Профиль']")
    # Кнопка «Выход» в личном кабинете
    LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выход']")