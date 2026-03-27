import pytest
from Pages.Loads import Loads

@pytest.mark.usefixtures("setup")
class Test_LoadScreen:

    def test_LoadScreen(self):
       l= Loads(self.driver)
       l.Loads()

    def test_AddNewLoad(self):
       l = Loads(self.driver)
       l.Add_Load()

    def test_selectLP(self):
       l = Loads(self.driver)
       l.LP()

    def test_NonServiciable_location(self):
       l = Loads(self.driver)
       l.Source1("ll")

    def test_selectSource(self):
       l = Loads(self.driver)
       l.Source("Chennai")


    def test_selectDestination(self):
       l = Loads(self.driver)
       l.destination()

    def test_selectTruck(self):
       l = Loads(self.driver)
       l.Truck_type()

    def test_selectWeight(self):
       l = Loads(self.driver)
       l.weight()

    def test_selectCommodity(self):
       l = Loads(self.driver)
       l.commodity()

    def test_selectPickupDate(self):
       l = Loads(self.driver)
       l.pickupDate()

    def test_selectExpDate(self):
       l = Loads(self.driver)
       l.expDate()

    def test_Price_availabl_orNot(self):
         l = Loads(self.driver)
         l.verify_price_not_available()

    def test_Submit(self):
       l = Loads(self.driver)
       l.Submit()

