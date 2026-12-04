import pytest
from selenium.webdriver.remote.webdriver import WebDriver

from pages.frames_page import FramesPage


pytestmark = [pytest.mark.advanced, pytest.mark.regression]


def test_iframe_contains_expected_text(browser: WebDriver) -> None:
    page = FramesPage(browser)
    page.open()

    page.switch_to_editor()
    try:
        assert page.content_text() == "Your content goes here."
    finally:
        page.switch_to_main_document()
