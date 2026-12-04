from pathlib import Path

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.ui import WebDriverWait

from .base_page import BasePage


class FileUploadPage(BasePage):
    path = "/upload"
    FILE_INPUT = (By.ID, "file-upload")
    UPLOAD_BUTTON = (By.ID, "file-submit")
    UPLOADED_FILE = (By.ID, "uploaded-files")

    def select_file(self, file_path: Path) -> None:
        self.driver.find_element(*self.FILE_INPUT).send_keys(
            str(file_path.resolve())
        )

    def upload(self) -> None:
        self.driver.find_element(*self.UPLOAD_BUTTON).click()

    def uploaded_file_name(self) -> str:
        element = WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_element_located(self.UPLOADED_FILE)
        )
        return element.text
