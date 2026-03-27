import pytest
from Pages.Customers import Customer
import softest
from ddt import ddt,data,file_data,unpack
from Utility.Utils import Utils

@pytest.mark.usefixtures("setup")
@ddt
class TestCustomer(softest.TestCase):

    @data(*Utils.read_excel("C:\\Users\\DB-L-128\\Downloads\\Search_data.xlsx", 'Sheet1'))
    @unpack
    def test_search(self, Name):
        s = Customer(self.driver)
        s.Search(Name)

    def test_LP(self):
        lp=Customer(self.driver)
        lp.Load_Provider()
        print("LP details displayed")

    def test_Credit_check(self):
        cc=Customer(self.driver)
        cc.Credit_check()

    def test_address(self):
        aa = Customer(self.driver)
        aa.LP_Address()

    def test_VP(self):
        vp = Customer(self.driver)
        vp.Vehicle_Provider()
        print("VP details displayed")

    def test_BothPersona(self):
        lp = Customer(self.driver)
        lp.Both_LPVP()
        print("Both LP & VP details displayed")


