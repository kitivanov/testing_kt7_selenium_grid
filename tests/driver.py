from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions

from tests.config import GRID_URL


def create_driver(browser):
    if browser == "chrome":
        options = ChromeOptions()
    elif browser == "firefox":
        options = FirefoxOptions()
    else:
        raise Exception(f"Unknown browser: {browser}")

    return webdriver.Remote(
        command_executor=GRID_URL,
        options=options
    )