import pytest
from selenium.common import StaleElementReferenceException
from selenium.webdriver.common.by import By
import time

from selenium.webdriver.support.wait import WebDriverWait

from Base.basedriver import basepage
from selenium.webdriver.support import expected_conditions as EC

class Customer(basepage):
    def __init__(self, driver):
        self.driver = driver

    def Load_Provider(self):
        LP= WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, "//a//span[text()='Customers']")))
        LP.click()
        a= WebDriverWait(self.driver, 30).until(
            EC.presence_of_element_located((By.XPATH,"//tr[@class='hover:bg-gray-50 cursor-pointer'][1]"))
        )
        a.click()
        self.driver.find_element(By.XPATH, "//button[.='KYC Details']").click()
        self.driver.find_element(By.XPATH, "//button[.='Credit Check']").click()
        self.driver.find_element(By.XPATH, "//button[.='Address Book']").click()
        self.driver.find_element(By.XPATH, "//button[.='Preferences']").click()
        time.sleep(2)

    def LP_Address(self):
        self.driver.find_element(By.XPATH, "//button[.='Address Book']").click()
        time.sleep(2)

        self.driver.find_element(By.XPATH, "//button[.='Add New Address']").click()
        self.driver.find_element(By.ID, "input-address-name*").send_keys("Street 1")
        self.driver.find_element(By.ID, "input-address*").send_keys("Street 1")
        self.driver.find_element(By.XPATH, '//div[@class="react-select__input-container css-1lx7dxn"]').click()
        l = self.driver.find_elements(By.XPATH, '//div[@role="option"]')
        time.sleep(2)
        for i in l:
            if i.text.strip() == "Delhi":
                i.click()
                break

        self.driver.find_element(By.XPATH, '//div[.="Select city"]').click()
        s = self.driver.find_elements(By.XPATH, '//div[@role="option"]')
        time.sleep(2)
        for i in s:
            if i.text.strip() == "Alipur":
                i.click()
                break

        self.driver.find_element(By.ID, "input-pincode*").send_keys("123456")
        self.driver.find_element(By.XPATH, '//button[.="Cancel"]').click()

        time.sleep(1)

    def Credit_check(self):
        self.driver.find_element(By.XPATH, "//button[.='Credit Check']").click()
        time.sleep(2)
        Edit= self.driver.find_elements(By.XPATH, "//div[@class='flex items-center mb-4 gap-4']//img")
        if Edit:
            Edit[0].click()
            self.driver.find_element(By.ID, "input-approved-credit-limit-(inr)*").send_keys("20000")
            self.driver.find_element(By.ID, "input-insurance-limit-(inr)*").send_keys("100000")

            file = r"C:\Users\DB-L-128\Downloads\Invoice-INV-000286.pdf"
            upload_input = self.driver.find_element(By.XPATH, "//input[@type='file']")
            upload_input.send_keys(file)
            self.driver.find_element(By.ID, "input-remarks*").send_keys("testing")
            time.sleep(2)
            self.driver.find_element(By.XPATH, "//div[@class='sm:col-span-6 flex justify-start mt-6']//button").click()
            self.driver.find_element(By.XPATH, "//button[.='Yes']").click()
            time.sleep(5)
        else:
            self.driver.find_element(By.ID, "input-approved-credit-limit-(inr)*").send_keys("20000")
            self.driver.find_element(By.ID, "input-insurance-limit-(inr)*").send_keys("100000")

            file= r"C:\Users\DB-L-128\Downloads\Invoice-INV-000286.pdf"
            upload_input = self.driver.find_element(By.XPATH, "//input[@type='file']")
            upload_input.send_keys(file)
            self.driver.find_element(By.ID, "input-remarks*").send_keys("testing")
            time.sleep(2)
            self.driver.find_element(By.XPATH, "//div[@class='sm:col-span-6 flex justify-start mt-6']//button").click()
            time.sleep(5)



    def Vehicle_Provider(self):
        self.driver.find_element(By.XPATH, "//*[text()='Customers']").click()
        VP= self.driver.find_element(By.XPATH, "//*[text()='Vehicle Provider']")
        VP.click()
        time.sleep(3)

    def Both_LPVP(self):
        both = self.driver.find_element(By.XPATH, "//*[text()='Both LP & VP']")
        both.click()
        time.sleep(3)


    def Search(self,name):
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

        # self.driver.find_element(By.XPATH, "//*[text()='Customers']").click()

        self.driver.find_element(By.ID, "input-field").send_keys(name)
        time.sleep(2)
        s= self.driver.find_elements(By.XPATH, "//tbody/tr")

        if len(s) > 0:
            print("Data Found")
        else:
            print("No data found")

        self.driver.find_element(By.XPATH, '//button[@aria-label="verify or clear action"]').click()
        time.sleep(3)


