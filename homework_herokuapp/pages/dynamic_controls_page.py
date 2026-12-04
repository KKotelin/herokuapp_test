from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.ui import WebDriverWait

from .base_page import BasePage


class DynamicControlsPage(BasePage):
    path = "/dynamic_controls"
    CHECKBOX = (By.CSS_SELECTOR, "#checkbox-example input[type='checkbox']")
    REMOVE_BUTTON = (By.CSS_SELECTOR, "#checkbox-example button")
    CHECKBOX_MESSAGE = (By.CSS_SELECTOR, "#checkbox-example #message")
    INPUT = (By.CSS_SELECTOR, "#input-example input")
    ENABLE_BUTTON = (By.CSS_SELECTOR, "#input-example button")
    INPUT_MESSAGE = (By.CSS_SELECTOR, "#input-example #message")

    def remove_checkbox(self) -> None:
        self.driver.find_element(*self.REMOVE_BUTTON).click()

    def wait_for_checkbox_message(self, text: str) -> None:
        WebDriverWait(self.driver, 10).until(
            expected_conditions.text_to_be_present_in_element(
                self.CHECKBOX_MESSAGE, text
            )
        )

    def checkbox_exists(self) -> bool:
        return bool(self.driver.find_elements(*self.CHECKBOX))

    def is_input_enabled(self) -> bool:
        return self.driver.find_element(*self.INPUT).is_enabled()

    def enable_input(self) -> None:
        self.driver.find_element(*self.ENABLE_BUTTON).click()

    def wait_for_input_message(self, text: str) -> None:
        WebDriverWait(self.driver, 10).until(
            expected_conditions.text_to_be_present_in_element(
                self.INPUT_MESSAGE, text
            )
        )
