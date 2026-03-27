import pytest
from selenium.common import TimeoutException, NoSuchElementException
from selenium.webdriver.common.by import By
import time

from selenium.webdriver.support.wait import WebDriverWait

from Base.basedriver import basepage
from selenium.webdriver.support import expected_conditions as EC

from Locators.locators import locators
from Testdata.Random_data import random_ACnumber
from selenium.webdriver.common.keys import Keys

class ConfirmedLoads(basepage):
    def __init__(self, driver):
        super().__init__(driver)
        # self.wait = WebDriverWait(self.driver, 20)


    def Loads(self):
        wait = WebDriverWait(self.driver, 10)
        Loads = wait.until(EC.element_to_be_clickable((By.XPATH, "//a//span[text()='Loads']")))
        Loads.click()

    def Confirmed(self):
        wait = WebDriverWait(self.driver, 10)
        c = wait.until(
        EC.visibility_of_element_located(
            (By.XPATH, "//button[normalize-space()='Confirmed']")
        )
    )
        c.click()

    def CheckStatus(self):
        wait = WebDriverWait(self.driver, 10)

        matching_status = wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//span[starts-with(normalize-space(),'Confirmed')]")
            )
        )

        assert matching_status.is_displayed()
        print("Confirmed status is visible")

    def Assign(self):
        # time.sleep(5)

        # self.driver.execute_script("arguments[0].click();", btn)
        # wait = WebDriverWait(self.driver, 20)
        # buttons = self.driver.find_elements(By.TAG_NAME, "button")
        # print("Total buttons:", len(buttons))
        # for b in buttons:
        #     if "Assign" in b.text:
        #         print("FOUND:", b.text)
        #
        # print(self.driver.find_element(By.TAG_NAME, "body").text)
        # try:
        #     a = wait.until(EC.visibility_of_element_located((By.XPATH, "//button[.='Assign Driver & Vehicle']")))
        #     # a.click()
        #     self.driver.execute_script("arguments[0].removeAttribute('disabled');", a)
        #     # self.driver.execute_script("arguments[0].click();", a)
        #
        #
        #
        # except NoSuchElementException:
        #     print(f"No load available")
        #
        #

        wait = WebDriverWait(self.driver, 20)

        wait.until(EC.url_contains("confirmed-loads"))
        self.driver.refresh()
        time.sleep(3)

        try:
            assign_btn = wait.until(
                lambda d: d.find_element(
                    By.XPATH, "//button[contains(.,'Assign Driver')]"
                )
            )

            wait.until(lambda d: assign_btn.is_enabled())
            assign_btn.click()
            print("Assign Driver & Vehicle clicked")

        except TimeoutException:
            print("Assign button still disabled")

        time.sleep(3)

    def Assign_truck(self):
        wait = WebDriverWait(self.driver, 30)

        truck_input = wait.until(
            EC.element_to_be_clickable((By.ID, "react-select-2-input"))
        )
        truck_input.click()

        truck_input.send_keys("TN09AB1234")
        time.sleep(1)
        truck_input.send_keys(Keys.ENTER)

    def Assign_driver(self):
        wait = WebDriverWait(self.driver, 30)

        driver_input = wait.until(
            EC.element_to_be_clickable((By.ID, "react-select-3-input")))

        driver_input.click()

        driver_input.send_keys("Ramesh")
        time.sleep(1)
        driver_input.send_keys(Keys.ENTER)

    def Submit(self):
        self.driver.find_element(By.XPATH, locators.Submit).click()
        time.sleep(1)
