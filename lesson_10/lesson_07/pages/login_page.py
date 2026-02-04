from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver


class LoginPage:
    """
    PageObject: страница авторизации Saucedemo.
    """

    URL = "https://www.saucedemo.com/"

    def __init__(self, driver: WebDriver):
        """
        Создаёт объект страницы логина.

        :param driver: Selenium WebDriver
        """
        self.driver = driver

    def open(self) -> None:
        """
        Открывает страницу логина.

        :return: None
        """
        self.driver.get(self.URL)

    def login(self, username: str, password: str) -> None:
        """
        Выполняет вход в систему.

        :param username: логин пользователя
        :param password: пароль пользователя
        :return: None
        """
        self.driver.find_element(By.ID, "user-name").send_keys(username)
        self.driver.find_element(By.ID, "password").send_keys(password)
        self.driver.find_element(By.ID, "login-button").click()
