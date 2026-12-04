from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.ui import WebDriverWait

from .base_page import BasePage


class FramesPage(BasePage):
    path = "/iframe"
    IFRAME = (By.ID, "mce_0_ifr")
    CONTENT = (By.CSS_SELECTOR, "#tinymce p")

    def switch_to_editor(self) -> None:
        frame = WebDriverWait(self.driver, 10).until(
            expected_conditions.presence_of_element_located(self.IFRAME)
        )
        self.driver.switch_to.frame(frame)

    def content_text(self) -> str:
        element = WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_element_located(self.CONTENT)
        )
        return element.text

    def switch_to_main_document(self) -> None:
        self.driver.switch_to.default_content()
