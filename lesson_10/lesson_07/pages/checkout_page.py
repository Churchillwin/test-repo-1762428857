from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver


class CheckoutPage:
    """
    PageObject: страница оформления заказа Saucedemo.
    """

    def __init__(self, driver: WebDriver):
        """
        Создаёт объект страницы оформления заказа.

        :param driver: Selenium WebDriver
        """
        self.driver = driver

    def fill_form(self, first_name: str, last_name: str, postal_code: str) -> None:
        """
        Заполняет форму покупателя и продолжает оформление.

        :param first_name: имя покупателя
        :param last_name: фамилия покупателя
        :param postal_code: почтовый индекс
        :return: None
        """
        self.driver.find_element(By.ID, "first-name").send_keys(first_name)
        self.driver.find_element(By.ID, "last-name").send_keys(last_name)
        self.driver.find_element(By.ID, "postal-code").send_keys(postal_code)
        self.driver.find_element(By.ID, "continue").click()

    def get_total(self) -> str:
        """
        Возвращает итоговую сумму заказа.

        :return: строка с Total (например: "Total: $58.29")
        """
        return self.driver.find_element(
            By.CLASS_NAME, "summary_total_label"
        ).text
