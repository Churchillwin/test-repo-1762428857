import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.fixture
def driver():
    driver = webdriver.Safari()
    driver.maximize_window()
    yield driver
    driver.quit()


def test_form_validation(driver):
    url = "https://bonigarcia.dev/selenium-webdriver-java/" \
          "data-types.html"
    driver.get(url)

    wait = WebDriverWait(driver, 10)
    locator = (By.CSS_SELECTOR, "input[name='first-name']")
    wait.until(EC.presence_of_element_located(locator))

    driver.find_element(
        By.CSS_SELECTOR, "input[name='first-name']"
    ).send_keys("Иван")
    driver.find_element(
        By.CSS_SELECTOR, "input[name='last-name']"
    ).send_keys("Петров")
    driver.find_element(
        By.CSS_SELECTOR, "input[name='address']"
    ).send_keys("Ленина, 55-3")
    driver.find_element(
        By.CSS_SELECTOR, "input[name='e-mail']"
    ).send_keys("test@skypro.com")
    driver.find_element(
        By.CSS_SELECTOR, "input[name='phone']"
    ).send_keys("+7985899998787")
    driver.find_element(
        By.CSS_SELECTOR, "input[name='city']"
    ).send_keys("Москва")
    driver.find_element(
        By.CSS_SELECTOR, "input[name='country']"
    ).send_keys("Россия")
    driver.find_element(
        By.CSS_SELECTOR, "input[name='job-position']"
    ).send_keys("QA")
    driver.find_element(
        By.CSS_SELECTOR, "input[name='company']"
    ).send_keys("SkyPro")

    submit_button = driver.find_element(
        By.CSS_SELECTOR, "button[type='submit']"
    )
    submit_button.click()

    wait.until(EC.presence_of_element_located((By.ID, "zip-code")))

    zip_code_field = driver.find_element(By.ID, "zip-code")
    zip_code_class = zip_code_field.get_attribute("class")
    assert "alert-danger" in zip_code_class, \
        f"Поле Zip code должно быть красным, класс: {zip_code_class}"

    green_fields = [
        "first-name",
        "last-name",
        "address",
        "e-mail",
        "phone",
        "city",
        "country",
        "job-position",
        "company"
    ]

    for field_id in green_fields:
        field = driver.find_element(By.ID, field_id)
        field_class = field.get_attribute("class")
        assert "alert-success" in field_class, \
            f"Поле {field_id} должно быть зеленым, класс: {field_class}"

    print("✓ Все проверки пройдены успешно!")
