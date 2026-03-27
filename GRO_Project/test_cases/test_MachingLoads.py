import pytest
from Pages.Matching import MatchingLoads

@pytest.mark.usefixtures("setup")
class Test_Matching_Load:

    def test_LoadScreen(self):
       l= MatchingLoads(self.driver)
       l.Loads()

    def test_MatchingScreen(self):
        l = MatchingLoads(self.driver)
        l.Maching()

    def test_Check_Status(self):
        l = MatchingLoads(self.driver)
        l.CheckStatus()

    def test_assist_booking(self):
        l = MatchingLoads(self.driver)
        l.Assist()

    def test_check_VP_Price(self):
        l = MatchingLoads(self.driver)
        l.Check_VP_Price()

    def test_select_VP(self):
        l = MatchingLoads(self.driver)
        l.VP()

    def test_assist_submit(self):
        l = MatchingLoads(self.driver)
        l.Submit()



