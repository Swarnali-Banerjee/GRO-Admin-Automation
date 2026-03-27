import pytest
from Pages.Add_Customer import Add_Customer
import allure

@pytest.mark.usefixtures("setup")
class TestCustomer:

    def test_mandatory_fields_LP(self):
        lp = Add_Customer(self.driver)
        lp.check_mandatory_fields_LP()

    def test_mandatory_fields_VP(self):
        lp = Add_Customer(self.driver)
        lp.check_mandatory_fields_VP()


    def test_Add_new_LP(self):
        lp=Add_Customer(self.driver)
        lp.Add_LP()
        print("LP created successfully")

    def test_Add_new_VP(self):
        vp=Add_Customer(self.driver)
        vp.Add_VP()
        print("VP created successfully")

    def test_Add_new_LPVP(self):
        lpvp=Add_Customer(self.driver)
        lpvp.Add_Both_LP_VP()
        print("Both LP & VP created successfully")