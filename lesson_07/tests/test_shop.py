from selenium import webdriver

from lesson_07.pages.login_page import LoginPage
from lesson_07.pages.products_page import ProductsPage
from lesson_07.pages.cart_page import CartPage
from lesson_07.pages.checkout_page import CheckoutPage


def test_shop_total():
    driver = webdriver.Firefox()

    try:
        login = LoginPage(driver)
        products = ProductsPage(driver)
        cart = CartPage(driver)
        checkout = CheckoutPage(driver)

        login.open()
        login.login("standard_user", "secret_sauce")

        products.add_product("Sauce Labs Backpack")
        products.add_product("Sauce Labs Bolt T-Shirt")
        products.add_product("Sauce Labs Onesie")
        products.go_to_cart()

        cart.checkout()
        checkout.fill_form("Ivan", "Petrov", "123456")

        total = checkout.get_total()

        assert total == "Total: $58.29"
    finally:
        driver.quit()
