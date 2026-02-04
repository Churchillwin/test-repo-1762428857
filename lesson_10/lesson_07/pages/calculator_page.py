from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver


class CalculatorPage:
    """
    PageObject: страница slow calculator.
    """

    DELAY_INPUT = (By.ID, "delay")
    RESULT = (By.CSS_SELECTOR, ".screen")

    def __init__(self, driver: WebDriver):
        """
        Создаёт объект страницы калькулятора.

        :param driver: Selenium WebDriver
        """
        self.driver = driver

    def open(self) -> None:
        """
        Открывает страницу калькулятора.

        :return: None
        """
        self.driver.get(
            "https://bonigarcia.dev/selenium-webdriver-java/"
            "slow-calculator.html"
        )

    def set_delay(self, value: int) -> None:
        """
        Устанавливает задержку выполнения операций.

        :param value: время задержки в секундах
        :return: None
        """
        delay = self.driver.find_element(*self.DELAY_INPUT)
        delay.clear()
        delay.send_keys(value)

    def press_button(self, value: str) -> None:
        """
        Нажимает кнопку калькулятора.

        :param value: символ кнопки (например: "7", "+", "=")
        :return: None
        """
        self.driver.find_element(
            By.XPATH, f"//span[text()='{value}']"
        ).click()

    def get_result(self) -> str:
        """
        Возвращает результат вычисления с экрана калькулятора.

        :return: строка результата
        """
        return self.driver.find_element(*self.RESULT).text
