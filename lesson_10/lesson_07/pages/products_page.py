from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver


class ProductsPage:
    """
    PageObject: страница товаров Saucedemo.
    """

    def __init__(self, driver: WebDriver):
        """
        Создаёт объект страницы товаров.

        :param driver: Selenium WebDriver
        """
        self.driver = driver

    def add_product(self, product_name: str) -> None:
        """
        Добавляет товар в корзину по названию.

        :param product_name: название товара на странице
        :return: None
        """
        xpath = (
            f"//div[text()='{product_name}']"
            "/ancestor::div[@class='inventory_item']"
            "//button"
        )
        self.driver.find_element(By.XPATH, xpath).click()

    def go_to_cart(self) -> None:
        """
        Переходит в корзину.

        :return: None
        """
        self.driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
