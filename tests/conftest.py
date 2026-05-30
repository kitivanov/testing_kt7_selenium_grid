import pytest

from .driver import create_driver

@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    driver = create_driver(request.param)
    yield driver
    driver.quit()
