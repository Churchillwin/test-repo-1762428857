from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver


class CartPage:
    """
    PageObject: страница корзины Saucedemo.
    """

    def __init__(self, driver: WebDriver):
        """
        Создаёт объект страницы корзины.

        :param driver: Selenium WebDriver
        """
        self.driver = driver

    def checkout(self) -> None:
        """
        Нажимает кнопку Checkout для оформления заказа.

        :return: None
        """
        self.driver.find_element(By.ID, "checkout").click()
