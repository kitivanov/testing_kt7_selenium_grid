import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from .config import BASE_URL, SLEEP_TIME
from .utils import open_page


def test_products_page(driver):
    """Проверка загрузки страницы товаров."""
    url = f"{BASE_URL}/products"
    open_page(driver, url)

    products = WebDriverWait(driver, 10).until(
        EC.presence_of_all_elements_located(
            (By.CSS_SELECTOR, ".product-image-wrapper")
        )
    )

    assert len(products) > 0


def test_product_details(driver):
    """Проверка открытия страницы товара."""
    url = f"{BASE_URL}/products"
    open_page(driver, url)

    driver.find_element(By.LINK_TEXT, "View Product").click()

    title = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, ".product-information h2")
        )
    )

    assert title.text != ""


def test_add_to_cart(driver):
    """Проверка добавления товара в корзину."""
    url = f"{BASE_URL}/products"
    open_page(driver, url)

    wait = WebDriverWait(driver, 10)

    wait.until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, ".add-to-cart"))
    ).click()

    wait.until(
        EC.element_to_be_clickable((By.LINK_TEXT, "View Cart"))
    ).click()

    cart_items = wait.until(
        EC.presence_of_all_elements_located((By.CSS_SELECTOR, "tr[id^='product']"))
    )

    time.sleep(SLEEP_TIME)

    assert len(cart_items) > 0