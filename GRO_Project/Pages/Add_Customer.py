from selenium.common import StaleElementReferenceException
from selenium.webdriver.common.by import By
import time

from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

from Utility.Utils import RandomData
from Base.basedriver import basepage
class Add_Customer(basepage):
    def __init__(self, driver):
        self.driver = driver

    def check_mandatory_fields_LP(self):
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

        WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, '//button[.="New Load Provider"]'))).click()
        time.sleep(1)
        self.driver.find_element(By.XPATH, "//button[text()='Add New Load Provider']").click()
        time.sleep(2)
        error_msgs = self.driver.find_elements(By.XPATH, "//p[@class='text-red-500 text-xs mt-1']")
        assert len(error_msgs) >= 5, "Expected error messages for mandatory fields are not displayed."
        self.driver.find_element(By.XPATH, "//button[.='Cancel']").click()


    def check_mandatory_fields_VP(self):

        WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, "//*[text()='Vehicle Provider']"))).click()
        WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, '//button[.="New Vehicle Provider"]'))).click()
        time.sleep(1)
        self.driver.find_element(By.XPATH, "//button[text()='Add New Vehicle Provider']").click()
        error_msgs = self.driver.find_elements(By.XPATH, "//p[@class='text-red-500 text-xs mt-1']")
        assert len(error_msgs) >=4, "Expected error messages for mandatory fields are not displayed."
        self.driver.find_element(By.XPATH, "//button[.='Cancel']").click()


    def Add_LP(self):
        a= WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, "//a//span[text()='Customers']")))
        a.click()
        self.driver.find_element(By.XPATH, '//button[.="New Load Provider"]').click()
        time.sleep(2)

        company = "Company_" + RandomData.random_string()
        lp_name = "LP_" + RandomData.random_string()
        phone = RandomData.random_phone()
        email = RandomData.random_email()

        self.driver.find_element(By.NAME, "companyName").send_keys(company)
        self.driver.find_element(By.NAME, "loadProviderName").send_keys(lp_name)
        self.driver.find_element(By.NAME, "contactNumber").send_keys(phone)
        self.driver.find_element(By.NAME, "emailAddress").send_keys(email)
        self.driver.find_element(By.NAME, "pincode").send_keys("123456")
        self.driver.find_element(By.XPATH, "//div[text()='Select...']").click()
        l= self.driver.find_elements(By.XPATH,'//div[@role="option"]')
        time.sleep(2)
        for i in l:
            if i.text.strip()=="LLP":
                i.click()
                break
        self.driver.find_element(By.XPATH, "//button[text()='Add New Load Provider']").click()
        time.sleep(2)

    def Add_VP(self):
        self.driver.find_element(By.XPATH, "//*[text()='Customers']").click()
        time.sleep(2)
        self.driver.find_element(By.XPATH, "//*[text()='Vehicle Provider']").click()
        time.sleep(2)
        self.driver.find_element(By.XPATH, '//button[.="New Vehicle Provider"]').click()
        time.sleep(2)

        company = "Company_" + RandomData.random_string()
        vp_name = "VP " + RandomData.random_string()
        phone = RandomData.random_phone()
        email = RandomData.random_email()

        self.driver.find_element(By.NAME, "companyName").send_keys(company)
        self.driver.find_element(By.NAME, "vehicleProviderName").send_keys(vp_name)
        self.driver.find_element(By.NAME, "contactNumber").send_keys(phone)
        self.driver.find_element(By.NAME, "emailAddress").send_keys(email)
        self.driver.find_element(By.NAME, "pincode").send_keys("123456")
        self.driver.find_element(By.XPATH, "//div[text()='Select...']").click()
        l = self.driver.find_elements(By.XPATH, '//div[@role="option"]')
        time.sleep(2)
        for i in l:
            if i.text.strip() == "LLP":
                i.click()
                break

        self.driver.find_element(By.XPATH, '//div[.="Search & Select preferred lanes"]').click()
        time.sleep(2)
        P= self.driver.find_elements(By.XPATH, '//div[@role="option"]')
        time.sleep(2)
        for i in P:
            if i.text.strip()=="Chennai - Bengaluru":
                i.click()
                break

        self.driver.find_element(By.XPATH, '//div[@class="min-w-[230px] undefined"]').click()
        T = self.driver.find_elements(By.XPATH, '//div[@role="option"]')
        time.sleep(2)
        for i in T:
            if i.text.strip() == "Closed - 20ft":
                i.click()
                break

        file = r"C:\Users\DB-L-128\Downloads\Invoice-INV-000286.pdf"
        upload_input = self.driver.find_element(By.XPATH, "//input[@type='file']")
        upload_input.send_keys(file)
        self.driver.execute_script("""arguments[0].dispatchEvent(new Event('change', { bubbles: true }));""", upload_input)
        time.sleep(5)

        self.driver.find_element(By.XPATH, "//button[text()='Add New Vehicle Provider']").click()
        time.sleep(2)

    def Add_Both_LP_VP(self):
        a = WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, "//a//span[text()='Customers']")))
        a.click()

        self.driver.find_element(By.XPATH, "//*[text()='Both LP & VP']").click()
        time.sleep(2)
        self.driver.find_element(By.XPATH, '//button[.="New Both LP & VP"]').click()
        time.sleep(2)

        company = "Company_" + RandomData.random_string()
        name = "Both_" + RandomData.random_string()
        phone = RandomData.random_phone()
        email = RandomData.random_email()

        self.driver.find_element(By.NAME, "companyName").send_keys(company)
        self.driver.find_element(By.NAME, "name").send_keys(name)
        self.driver.find_element(By.NAME, "contactNumber").send_keys(phone)
        self.driver.find_element(By.NAME, "emailAddress").send_keys(email)
        self.driver.find_element(By.NAME, "pincode").send_keys("123456")
        self.driver.find_element(By.XPATH, "//div[text()='Select...']").click()
        l = self.driver.find_elements(By.XPATH, '//div[@role="option"]')
        time.sleep(2)
        for i in l:
            if i.text.strip() == "LLP":
                i.click()
                break

        self.driver.find_element(By.XPATH, '//div[.="Search & Select preferred lanes"]').click()
        time.sleep(2)
        P = self.driver.find_elements(By.XPATH, '//div[@role="option"]')
        time.sleep(2)
        for i in P:
            if i.text.strip() == "Chennai - Bengaluru":
                i.click()
                break

        file = r"C:\Users\DB-L-128\Downloads\Invoice-INV-000286.pdf"
        upload_input = self.driver.find_element(By.XPATH, "//input[@type='file']")
        upload_input.send_keys(file)
        self.driver.execute_script("""arguments[0].dispatchEvent(new Event('change', { bubbles: true }));""",
                                   upload_input)
        time.sleep(5)

        self.driver.find_element(By.XPATH, '//div[@class="min-w-[230px] undefined"]').click()
        T = self.driver.find_elements(By.XPATH, '//div[@role="option"]')
        time.sleep(2)
        for i in T:
            if i.text.strip() == "Closed - 20ft":
                i.click()
                break

        self.driver.find_element(By.XPATH, "//button[text()='Add New Both LP & VP Provider']").click()
        time.sleep(2)










