from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_session_storage_auth():
    driver = webdriver.Chrome()

    # Откройте страницу https://gitflic.ru/.
    driver.get("https://gitflic.ru/")

    # Установите cookie пользователя 1.
    driver.add_cookie(
        {
            "name": "SESSION",
            "value": "NDI4MDcyZTMtZDNiZi00ODE5LWFkZTQtMWZiYzk0MmUyNWNl",
            "domain": "gitflic.ru",
        }
    )

    # Обновите страницу.
    driver.refresh()

    # Перейдите на страницу пользователя 1.
    driver.get("https://gitflic.ru/user/anastasia0711132")

    # Сохраните текущий URL.
    url_1 = driver.current_url
    WebDriverWait(driver, 10).until(
        EC.text_to_be_present_in_element(
            (By.CSS_SELECTOR, ".user-profile__username b"), "@anastasia0711132"
        )
    )

    # Разлогиньтесь (очистите куки).
    driver.delete_all_cookies()

    # Установите cookie пользователя 2.
    driver.add_cookie(
        {
            "name": "SESSION",
            "value": "NjU1MDcyYzUtNTZkNy00ZmE2LWJlMGYtZjJmOTNiMGViZjU2",
            "domain": "gitflic.ru",
        }
    )

    # Обновите страницу.
    driver.refresh()

    # Перейдите на страницу пользователя 2.
    driver.get("https://gitflic.ru/user/anastasia2311170")

    # Сохраните текущий URL.
    url_2 = driver.current_url
    WebDriverWait(driver, 10).until(
        EC.text_to_be_present_in_element(
            (By.CSS_SELECTOR, ".user-profile__username b"), "@anastasia2311170"
        )
    )

    # Проверьте, что URL для пользователя 1 и пользователя 2 различаются.
    assert url_1 != url_2

    driver.quit()
