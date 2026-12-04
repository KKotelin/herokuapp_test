import pytest
from selenium.webdriver.remote.webdriver import WebDriver

from pages.dynamic_controls_page import DynamicControlsPage


pytestmark = [pytest.mark.advanced, pytest.mark.regression]


def test_checkbox_can_be_removed(browser: WebDriver) -> None:
    page = DynamicControlsPage(browser)
    page.open()

    assert page.checkbox_exists()
    page.remove_checkbox()
    page.wait_for_checkbox_message("It's gone!")

    assert not page.checkbox_exists()


def test_disabled_input_can_be_enabled(browser: WebDriver) -> None:
    page = DynamicControlsPage(browser)
    page.open()

    assert not page.is_input_enabled()
    page.enable_input()
    page.wait_for_input_message("It's enabled!")

    assert page.is_input_enabled()
