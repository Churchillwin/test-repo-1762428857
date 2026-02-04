import allure
from allure_commons.types import Severity
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait

from lesson_07.pages.calculator_page import CalculatorPage


@allure.title("Проверка работы калькулятора")
@allure.description(
    "Открываем slow calculator, выполняем вычисление 7 + 8 и проверяем результат"
)
@allure.feature("Calculator")
@allure.severity(Severity.NORMAL)
def test_calculator():
    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, 50)

    try:
        with allure.step("Открываем страницу калькулятора"):
            page = CalculatorPage(driver)
            page.open()

        with allure.step("Устанавливаем задержку 45 секунд"):
            page.set_delay(45)

        with allure.step("Вводим выражение 7 + 8"):
            page.press_button("7")
            page.press_button("+")
            page.press_button("8")

        with allure.step("Нажимаем ="):
            page.press_button("=")

        with allure.step("Ожидаем появления результата 15"):
            wait.until(lambda d: page.get_result() == "15")

        with allure.step("Проверяем результат вычисления"):
            assert page.get_result() == "15"

    finally:
        driver.quit()
