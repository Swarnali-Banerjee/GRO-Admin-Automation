import pytest
from selenium.common import TimeoutException, NoSuchElementException
from selenium.webdriver.common.by import By
import time

from selenium.webdriver.support.wait import WebDriverWait

from Base.basedriver import basepage
from selenium.webdriver.support import expected_conditions as EC

from Locators.locators import locators
from selenium.webdriver.common.keys import Keys

class MatchingLoads(basepage):
    def __init__(self, driver):
        self.driver = driver


    def Loads(self):
        wait = WebDriverWait(self.driver, 30)
        Loads = wait.until(EC.element_to_be_clickable((By.XPATH, "//a//span[text()='Loads']")))
        Loads.click()

    def Maching(self):
        wait = WebDriverWait(self.driver, 30)
        Loads = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[.='Matching']")))
        Loads.click()

    def CheckStatus(self):
        wait = WebDriverWait(self.driver, 10)

        matching_status = wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//span[starts-with(normalize-space(),'Matching')]")
            )
        )

        assert matching_status.is_displayed()
        print("Matching status is visible")

    def Assist(self):
        wait = WebDriverWait(self.driver, 30)
        try:
            a = wait.until(EC.element_to_be_clickable((By.XPATH, "//span[.='Assist Booking']")))
            a.click()

        except NoSuchElementException:
            print(f"No load available")

    def Check_VP_Price(self):
        wait = WebDriverWait(self.driver, 10)
        vp = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[.='Check VP Price']")))
        vp.click()

    def VP(self):
        wait = WebDriverWait(self.driver, 10)
        vp = wait.until(EC.element_to_be_clickable((By.XPATH, "//div[.='Search Vehicle Provider']//input")))
        vp.click()
        vp.send_keys("Kitkat")
        time.sleep(2)
        vp.send_keys(Keys.ENTER)

        time.sleep(5)

    def Submit(self):
        self.driver.find_element(By.XPATH, locators.Submit).click()
        time.sleep(3)

















    def assist_booking_if_load_present(driver, load_id):
        wait = WebDriverWait(driver, 15)

        try:
            # Locate the load card using Load ID
            load_card = wait.until(
                EC.presence_of_element_located((
                    By.XPATH,
                    f"//h2[normalize-space()='{load_id}']"
                ))
            )

            assist_btn = load_card.find_element(
                By.XPATH,
                ".//button[.//span[normalize-space()='Assist Booking']]"
            )

            assist_btn.click()


        except TimeoutException:
            print(f"No load available with Load ID: {load_id}")



