import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from .config import BASE_URL, SLEEP_TIME
from .utils import open_page


def test_login_success(driver):
    """Проверка успешного входа пользователя в систему."""
    open_page(driver, f"{BASE_URL}/login")

    wait = WebDriverWait(driver, 10)

    email = "testuser_3f2a9c7d8b@mail.com"
    password = "testuser_3f2a9c7d8b"

    # ввод данных
    driver.find_element(By.NAME, "email").send_keys(email)
    driver.find_element(By.NAME, "password").send_keys(password)

    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

    logout_btn = wait.until(
        EC.visibility_of_element_located((By.LINK_TEXT, "Logout"))
    )
    time.sleep(SLEEP_TIME)

    assert logout_btn.is_displayed()


def test_login_invalid_credentials(driver):
    """Проверка отображения ошибки при неверных учетных данных."""
    open_page(driver, f"{BASE_URL}/login")

    driver.find_element(By.NAME, "email").send_keys("wrong@mail.com")
    driver.find_element(By.NAME, "password").send_keys("123456")
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

    error = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            (By.XPATH, "//*[contains(text(),'email') or contains(text(),'password') or contains(text(),'incorrect')]"))
    )
    time.sleep(SLEEP_TIME)

    assert error.is_displayed()


def test_contact_form_submit(driver):
    """Проверка успешной отправки контактной формы."""
    open_page(driver, f"{BASE_URL}/contact_us")

    driver.find_element(By.NAME, "name").send_keys("Test User")
    driver.find_element(By.NAME, "email").send_keys("test@mail.com")
    driver.find_element(By.NAME, "message").send_keys("Hello world!")

    driver.find_element(By.NAME, "submit").click()

    alert = WebDriverWait(driver, 5).until(
        EC.alert_is_present()
    )

    time.sleep(SLEEP_TIME)

    alert.accept()