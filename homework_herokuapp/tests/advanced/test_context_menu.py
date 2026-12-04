import pytest
from selenium.webdriver.remote.webdriver import WebDriver

from pages.context_menu_page import ContextMenuPage


pytestmark = [pytest.mark.advanced, pytest.mark.regression]


def test_context_menu_displays_alert(browser: WebDriver) -> None:
    page = ContextMenuPage(browser)
    page.open()

    page.open_context_menu()
    alert = page.wait_for_alert()
    try:
        assert alert.text == "You selected a context menu"
    finally:
        alert.accept()
