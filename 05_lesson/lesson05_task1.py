from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("http://uitestingplayground.com/classattr")

button = driver.find_element(By.CLASS_NAME, "btn-primary")
button.click()

driver.quit()
