from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_dynamic_loading():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get("https://the-internet.herokuapp.com/dynamic_loading/2")

    driver.find_element(By.CSS_SELECTOR, "#start button").click()

    WebDriverWait(driver, 10).until(
        EC.text_to_be_present_in_element((
            By.CSS_SELECTOR, "#finish"), "Hello World!")
    )

    driver.save_screenshot("full_screen.png")

    finish_element = driver.find_element(By.CSS_SELECTOR, "#finish")
    assert finish_element.text == "Hello World!", "Текст не совпал!"

    driver.quit()
