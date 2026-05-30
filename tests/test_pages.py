from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from .config import BASE_URL
from .utils import open_page


def test_homepage(driver):
    """Проверка загрузки главной страницы и отображения логотипа."""
    url = f"{BASE_URL}"
    open_page(driver, url)

    logo = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, "img[alt='Website for automation practice']")
        )
    )

    assert logo.is_displayed()


def test_login_page(driver):
    """Проверка  страницы логина."""
    url = f"{BASE_URL}/login"
    open_page(driver, url)

    email = driver.find_element(By.NAME, "email")
    password = driver.find_element(By.NAME, "password")

    assert email.is_displayed()
    assert password.is_displayed()


def test_contact_page(driver):
    """Проверка формы обратной связи."""
    url = f"{BASE_URL}/contact_us"
    open_page(driver, url)

    assert driver.find_element(By.NAME, "name").is_displayed()
    assert driver.find_element(By.NAME, "email").is_displayed()
    assert driver.find_element(By.NAME, "message").is_displayed()