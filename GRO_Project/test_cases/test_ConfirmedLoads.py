import pytest
from Pages.Confirmed import ConfirmedLoads

@pytest.mark.usefixtures("setup")
class Test_Matching_Load:

    def test_LoadScreen(self):
       l= ConfirmedLoads(self.driver)
       l.Loads()

    def test_ConfirmedScreen(self):
        l= ConfirmedLoads(self.driver)
        l.Confirmed()

    def test_Check_Status(self):
        l= ConfirmedLoads(self.driver)
        l.CheckStatus()

    def test_assign_driveANDtruck(self):
        l= ConfirmedLoads(self.driver)
        l.Assign()

