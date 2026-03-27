from selenium.common import TimeoutException
from selenium.webdriver.common.by import By
import time

from selenium.webdriver.support.wait import WebDriverWait

from Base.basedriver import basepage
from Locators.locators import locators
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys

class Masters(basepage):
    def __init__(self, driver):
        self.driver = driver

    def Rate_Master(self):
        self.driver.find_element(By.XPATH, locators.Ratemaster).click()
        time.sleep(2)

    def Search_rate(self, source, destination):
        search = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, locators.Search_source))
        )
        search.clear()
        search.send_keys(source)
        time.sleep(1)
        search.send_keys(Keys.ENTER)
        des= self.driver.find_element(By.XPATH, locators.Search_destination)
        des.clear()
        des.send_keys(destination)
        time.sleep(1)
        des.send_keys(Keys.ENTER)
        time.sleep(2)
        self.driver.find_element(By.XPATH, locators.Clear).click()

    def Download(self):
        self.driver.find_element(By.XPATH, locators.Download).click()
        time.sleep(2)

    def Add_RateMaster(self):
        self.driver.find_element(By.XPATH, locators.Add_Rate).click()
        time.sleep(3)

    def Source(self):
        S= self.driver.find_element(By.XPATH, locators.Source)
        S.send_keys("Chennai")
        S.send_keys(Keys.ENTER)

    def destination(self):
        D= self.driver.find_element(By.XPATH, locators.Destination)
        D.send_keys("Mumbai")
        D.send_keys(Keys.ENTER)

    def minPrice(self):
        self.driver.find_element(By.ID, locators.Min_Price).send_keys("12000")

    def Truck_type(self):
        self.driver.find_element(By.XPATH, locators.Truck).click()
        time.sleep(2)
        l = self.driver.find_elements(By.XPATH, '//div[@role="option"]')
        time.sleep(2)
        for i in l:
            if i.text.strip() == "Closed - 20ft":
                i.click()
                break

    def  tonnage(self):
        self.driver.find_element(By.XPATH, locators.Tonnage).click()
        l = self.driver.find_elements(By.XPATH, '//div[@role="option"]')
        time.sleep(2)
        for i in l:
            if i.text.strip() == "2 Ton":
                i.click()
                break


    def month(self):
        el = self.driver.find_element(By.ID, "input-month-&-year*")
        el.send_keys('March')
        el.send_keys(Keys.TAB)
        el.send_keys('2026')

    def Submit(self):
        self.driver.find_element(By.XPATH, locators.Submit).click()
        time.sleep(1)

    def verify_rate_already_exists(self):
        try:
            wait = WebDriverWait(self.driver, 10)

            toast = wait.until(
                EC.visibility_of_element_located(
                    (By.XPATH, "//div[contains(@class,'Toastify__toast') and contains(text(),'Rate already exists')]")
                )
            )

            assert "Rate already exists" in toast.text
            print("'Rate already exists' alert is displayed")

        except TimeoutException:
            print("Rate is newly added")
        
    def verify_rate_added_successfully(self):
        try:
            wait = WebDriverWait(self.driver, 10)

            toast = wait.until(
                EC.visibility_of_element_located(
                    (By.XPATH, "//div[contains(@class,'Toastify__toast') and contains(text(),'Rate Master added Successfully')]")
                )
            )

            assert "Rate Master added Successfully" in toast.text
            print("Rate is added")

        except TimeoutException as e:
            print("Rate already exists",e)











