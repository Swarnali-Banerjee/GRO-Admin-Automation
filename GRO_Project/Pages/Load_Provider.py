import pytest
from selenium.common import StaleElementReferenceException
from selenium.webdriver.common.by import By
import time

from selenium.webdriver.support.wait import WebDriverWait

from Base.basedriver import basepage
from selenium.webdriver.support import expected_conditions as EC
from Utility.Utils import RandomData
from selenium.webdriver.common.keys import Keys

class LP(basepage):
    def __init__(self, driver):
        self.driver = driver


    def Load_Provider(self):
        for attempt in range(3):
            try:
                a = WebDriverWait(self.driver, 30).until(
                    EC.element_to_be_clickable((By.XPATH, "//a//span[text()='Customers']")))
                a.click()
                break

            except StaleElementReferenceException:
                time.sleep(1)
        else:
            raise Exception("Error messages are stale even after retries")

    def Company_info(self):
        a = WebDriverWait(self.driver, 30).until(
            EC.presence_of_element_located((By.XPATH, "//tr[@class='hover:bg-gray-50 cursor-pointer'][1]"))
        )
        a.click()

    def Update_Info(self):
        time.sleep(2)
        self.driver.find_element(By.XPATH, "//div[@class='pt-0.5']//img").click()

    def Adrees1(self):
        a= self.driver.find_element(By.ID, "input-address-name*")
        a.clear()
        a.send_keys("Street 1")
    def Address2(self):
        a= self.driver.find_element(By.ID, "input-full-address*")
        a.clear()
        a.send_keys("Street 1")
    def State(self):
        self.driver.find_element(By.XPATH, '//div[@class="react-select__input-container css-1lx7dxn"]').click()
        l = self.driver.find_elements(By.XPATH, '//div[@role="option"]')
        time.sleep(2)
        for i in l:
            if i.text.strip() == "Delhi":
                i.click()
                break
    def City(self):
        a= self.driver.find_element(By.XPATH, '//div[.="Select city"]')
        a.click()
        s= self.driver.find_elements(By.XPATH, '//div[@role="option"]')
        time.sleep(2)
        for i in s:
            if i.text.strip() == "Delhi":
                i.click()
                break

        time.sleep(4)
    def Pincode(self):
        self.driver.find_element(By.ID, "input-pincode*").send_keys("123456")

    def beneficiary(self):
        b= self.driver.find_element(By.NAME, "beneficiaryName")
        b.clear()
        b.send_keys("Ria")

    def accountNumber(self):
        a= self.driver.find_element(By.NAME, "accountNumber")
        a.clear()
        account= RandomData.random_ACnumber()
        a.send_keys(account)

    def IFSC(self):
        m= self.driver.find_element(By.NAME, "ifscCode")
        m.clear()
        m.send_keys("HDFC0001000")

    def Bank(self):
        a = self.driver.find_element(By.NAME, "bankName")
        a.clear()
        a.send_keys("HDFC")

    def Branch(self):
        a = self.driver.find_element(By.NAME, "branchName")
        a.clear()
        a.send_keys("HDFC")
        time.sleep(2)
    def Update(self):
        self.driver.find_element(By.XPATH, '//button[.="Update Details"]').click()
        self.driver.find_element(By.XPATH, "//button[.='Yes']").click()
        time.sleep(4)




