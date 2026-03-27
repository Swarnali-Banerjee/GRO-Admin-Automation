import pytest
from selenium.webdriver.common.by import By
import time

@pytest.mark.usefixtures("setup")
class TestHomePage:

    def test_dashboard_title(self):
        driver = self.driver
        time.sleep(3)

        self.driver.find_element(By.XPATH, "//*[text()='gro']")

        print("✔ Dashboard title verification passed")
