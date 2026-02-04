import allure
from allure_commons.types import Severity
from selenium import webdriver

from lesson_07.pages.login_page import LoginPage
from lesson_07.pages.products_page import ProductsPage
from lesson_07.pages.cart_page import CartPage
from lesson_07.pages.checkout_page import CheckoutPage


@allure.title("Проверка итоговой суммы заказа")
@allure.description("Добавляем товары в корзину и проверяем сумму Total")
@allure.feature("Shop")
@allure.severity(Severity.CRITICAL)
def test_shop_total():
    driver = webdriver.Firefox()

    try:
        with allure.step("Открываем страницу логина"):
            login = LoginPage(driver)
            login.open()

        with allure.step("Авторизуемся пользователем"):
            login.login("standard_user", "secret_sauce")

        products = ProductsPage(driver)

        with allure.step("Добавляем товары в корзину"):
            products.add_product("Sauce Labs Backpack")
            products.add_product("Sauce Labs Bolt T-Shirt")
            products.add_product("Sauce Labs Onesie")

        with allure.step("Переходим в корзину"):
            products.go_to_cart()

        cart = CartPage(driver)

        with allure.step("Оформляем заказ"):
            cart.checkout()

        checkout = CheckoutPage(driver)

        with allure.step("Заполняем форму доставки"):
            checkout.fill_form("Ivan", "Petrov", "123456")

        with allure.step("Проверяем итоговую сумму"):
            total = checkout.get_total()
            assert total == "Total: $58.29"

    finally:
        driver.quit()