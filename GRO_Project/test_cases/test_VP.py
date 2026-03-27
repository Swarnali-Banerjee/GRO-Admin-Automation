import pytest
from Pages.Vehicle_Provider import VP

@pytest.mark.usefixtures("setup")
class Test_VehicleProvider:
    vp = None

    def setup_method(self):
        if Test_VehicleProvider.vp is None:
            Test_VehicleProvider.vp = VP(self.driver)


    def test_VP(self):
        self.vp.Vehicle_Provider()
        print("VP details displayed")

    def test_Company_info(self):
        self.vp.Company_info()
        self.vp.page_scroll()

    def test_update_info(self):
        self.vp.Update_Info()

    def test_address1(self):
        self.vp.Adrees1()

    def test_address2(self):
        self.vp.Address2()

    def test_state(self):
        self.vp.State()

    def test_City(self):
        self.vp.City()

    def test_pincode(self):
        self.vp.Pincode()

    def test_Update(self):
        self.vp.Update()

    def test_bankDetails(self):
        self.vp.bankDetails()

    def test_beneficiary(self):
        self.vp.beneficiary()

    def test_accountNumber(self):
        self.vp.accountNumber()

    def test_IFSC(self):
        self.vp.IFSC()

    def test_Bank(self):
        self.vp.Bank()

    def test_Branch(self):
        self.vp.Branch()

    def test_Cheque(self):
        self.vp.Cheque()

    def test_UpdateBank(self):
        self.vp.UpdateBank()








