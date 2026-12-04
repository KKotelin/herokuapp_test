from pathlib import Path

import pytest
from selenium.webdriver.remote.webdriver import WebDriver

from pages.file_upload_page import FileUploadPage


pytestmark = [pytest.mark.advanced, pytest.mark.regression]


def test_file_can_be_uploaded(browser: WebDriver, tmp_path: Path) -> None:
    file_path = tmp_path / "test_upload.txt"
    file_path.write_text("Test file for upload.", encoding="utf-8")

    page = FileUploadPage(browser)
    page.open()
    page.select_file(file_path)
    page.upload()

    assert page.uploaded_file_name() == file_path.name
