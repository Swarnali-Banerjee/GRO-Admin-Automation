import pytest
from Pages.Load_Provider import LP

@pytest.mark.usefixtures("setup")
class Test_LoadProvider:
    lp = None

    def setup_method(self):
        if Test_LoadProvider.lp is None:
            Test_LoadProvider.lp = LP(self.driver)

    def test_LP(self):
        self.lp.Load_Provider()
        print("LP details displayed")

    def test_Company_info(self):
        self.lp.Company_info()

    def test_update_info(self):
        self.lp.Update_Info()

    def test_address1(self):
        self.lp.Adrees1()

    def test_address2(self):
        self.lp.Address2()

    def test_state(self):
        self.lp.State()

    def test_City(self):
        self.lp.City()

    def test_pincode(self):
        self.lp.Pincode()

    def test_beneficiary(self):
        self.lp.beneficiary()

    def test_accountNumber(self):
        self.lp.accountNumber()

    def test_IFSC(self):
        self.lp.IFSC()

    def test_Bank(self):
        self.lp.Bank()

    def test_Branch(self):
        self.lp.Branch()

    def test_Update(self):
        self.lp.Update()





