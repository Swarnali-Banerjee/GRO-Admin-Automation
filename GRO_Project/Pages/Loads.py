import pytest
from selenium.common import StaleElementReferenceException
from selenium.webdriver.common.by import By
import time

from selenium.webdriver.support.wait import WebDriverWait

from Base.basedriver import basepage
from selenium.webdriver.support import expected_conditions as EC

from Locators.locators import locators
from Testdata.Random_data import random_ACnumber
from selenium.webdriver.common.keys import Keys

class Loads(basepage):
    def __init__(self, driver):
        self.driver = driver


    def Loads(self):
        for attempt in range(3):
            try:
                a = WebDriverWait(self.driver, 30).until(
                    EC.element_to_be_clickable((By.XPATH, "//a//span[text()='Loads']")))
                a.click()
                break

            except StaleElementReferenceException:
                time.sleep(1)
        else:
            raise Exception("Error messages are stale even after retries")


        # wait = WebDriverWait(self.driver, 30)
        # Loads = wait.until(EC.element_to_be_clickable((By.XPATH, "//a//span[text()='Loads']")))
        # Loads.click()

    def Add_Load(self):
        wait = WebDriverWait(self.driver, 30)
        Loads = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[.='Add New Load']")))
        Loads.click()

    def LP(self):
        S = self.driver.find_element(By.XPATH, locators.LP)
        S.send_keys("Lays")
        time.sleep(2)
        S.send_keys(Keys.ENTER)

    def Source1(self,a):
        S= self.driver.find_element(By.XPATH, locators.Source)
        S.send_keys(a)
        time.sleep(2)
        S.send_keys(Keys.ENTER)
        msg = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(
                (By.XPATH, "//*[contains(text(),'not serviceable')]")
            )
        )

        assert msg.is_displayed()
        print("Location not serviciable")

    def Source(self,a):
        S= self.driver.find_element(By.XPATH, locators.Source)
        S.clear()
        S.send_keys(a)
        time.sleep(2)
        S.send_keys(Keys.ENTER)


    def destination(self):
        D= self.driver.find_element(By.XPATH, locators.Destination)
        D.send_keys("Mumbai")
        time.sleep(2)
        D.send_keys(Keys.ENTER)


    def Truck_type(self):
        self.driver.find_element(By.XPATH, locators.Truck).click()
        time.sleep(2)
        l = self.driver.find_elements(By.XPATH, '//div[@role="option"]')
        time.sleep(2)
        for i in l:
            if i.text.strip() == "Closed - 20ft":
                i.click()
                break

    def weight(self):
        self.driver.find_element(By.XPATH, locators.Weight).click()
        l = self.driver.find_elements(By.XPATH, '//div[@role="option"]')
        time.sleep(2)
        for i in l:
            if i.text.strip() == "1":
                i.click()
                break


    def commodity(self):
        self.driver.find_element(By.XPATH, locators.Commodity).click()
        l = self.driver.find_elements(By.XPATH, '//div[@role="option"]')
        time.sleep(2)
        for i in l:
            if i.text.strip() == "FMCD":
                i.click()
                break


    def pickupDate(self):
        d= self.driver.find_element(By.XPATH, locators.Pickup_Date)
        d.click()
        d.send_keys(Keys.ENTER)


    def expDate(self):
        wait = WebDriverWait(self.driver, 10)
        self.driver.find_element(By.XPATH, locators.ExpDel_Date).click()
        time.sleep(1)

        wait.until(EC.element_to_be_clickable((
            By.XPATH,
            "//div[@role='option' "
            "and contains(@class,'react-datepicker__day') "
            "and not(contains(@class,'react-datepicker__day--disabled'))][2]"))).click()

        time.sleep(3)

    def verify_price_not_available(self):
        try:
            # Verify "Price not available" message is displayed
            msg = WebDriverWait(self.driver, 10).until(
                EC.visibility_of_element_located(
                    (By.XPATH, "//*[contains(text(),'Price suggestions not available for this post combination')]")
                )
            )
            assert msg.is_displayed()
            print("Price not available message displayed")

        except Exception as e:
            print("Price is available")


    def Submit(self):
        try:
            submit = self.driver.find_element(By.XPATH, locators.Submit)
            submit.click()
            time.sleep(5)
            print("Load added successfully")

        except Exception as e:
            print("Price not available, cannot submit the load", e)
        time.sleep(3)










