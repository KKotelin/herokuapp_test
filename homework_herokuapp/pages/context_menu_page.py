from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.alert import Alert
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.ui import WebDriverWait

from .base_page import BasePage


class ContextMenuPage(BasePage):
    path = "/context_menu"
    HOT_SPOT = (By.ID, "hot-spot")

    def open_context_menu(self) -> None:
        element = self.driver.find_element(*self.HOT_SPOT)
        ActionChains(self.driver).context_click(element).perform()

    def wait_for_alert(self) -> Alert:
        return WebDriverWait(self.driver, 10).until(
            expected_conditions.alert_is_present()
        )
