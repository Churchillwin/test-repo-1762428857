from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait

from lesson_07.pages.calculator_page import CalculatorPage


def test_calculator():
    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, 50)

    page = CalculatorPage(driver)
    page.open()
    page.set_delay(45)

    page.press_button("7")
    page.press_button("+")
    page.press_button("8")
    page.press_button("=")

    wait.until(lambda d: page.get_result() == "15")

    assert page.get_result() == "15"

    driver.quit()
