# Sprint_5 — Автоматизация UI-тестирования Stellar Burgers

Проект с автотестами на **Python + Pytest + Selenium WebDriver** для веб-приложения [Stellar Burgers](https://stellarburgers.education-services.ru/).

## Структура проекта
- `conftest.py` — фикстура инициализации и закрытия браузера Google Chrome (`driver.quit()`).
- `locators.py` — XPath-локаторы элементов страниц.
- `urls.py` — URL-адреса тестируемого сервиса.
- `data.py` — тестовые данные и генераторы уникального email и пароля.
- `tests/test_registration.py` — проверка успешной регистрации и ошибки при коротком пароле.
- `tests/test_login.py` — проверка входа 4 способами (кнопка на главной, Личный кабинет, форма регистрации, форма восстановления пароля).
- `tests/test_profile.py` — проверка перехода в Личный кабинет, возврата в Конструктор (по кнопке и логотипу) и выхода из аккаунта.
- `tests/test_constructor.py` — проверка переключения вкладок «Булки», «Соусы», «Начинки».

## Запуск тестов
```bash
pytest -v