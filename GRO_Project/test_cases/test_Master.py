import pytest
from Pages.Master import Masters
import softest
from ddt import ddt,data,file_data,unpack
from Utility.Utils import Utils
@pytest.mark.usefixtures("setup")
@ddt
class Test_Master(softest.TestCase):

    @pytest.mark.sanity
    def test_Ratemaster(self):
        m=Masters(self.driver)
        m.page_scroll()
        m.Rate_Master()

    # @pytest.mark.parametrize("source,destination", [
    #     ("Chennai", "Raipur"),
    #     ("Bangalore", "Delhi"),
    #     ("Hyderabad", "Chennai")])


    @file_data('../test_data/test_data.json')
    # @data(*Utils.read_excel("C:\\Users\\DB-L-128\\PycharmProjects\\GRO_Project\\test_data\\Search_data.xlsx","Sheet2"))
    @unpack
    def test_SearchRate(self, source, destination):
        print(source,destination)
        p= Masters(self.driver)
        self.driver.refresh()
        p.Search_rate(source,destination)

    @pytest.mark.regression
    def test_downloadXLSX(self):
        s=Masters(self.driver)
        s.Download()

    def test_Add_Rate(self):
        m=Masters(self.driver)
        m.Add_RateMaster()

    def test_source(self):
        m = Masters(self.driver)
        m.Source()

    def test_destination(self):
        m= Masters(self.driver)
        m.destination()

    def test_Price(self):
        m = Masters(self.driver)
        m.minPrice()

    def test_truck(self):
        m = Masters(self.driver)
        m.Truck_type()

    def test_tonnage(self):
        m = Masters(self.driver)
        m.tonnage()

    def test_month(self):
        m = Masters(self.driver)
        m.month()

    def test_submit(self):
        m = Masters(self.driver)
        m.Submit()

    def test_rate_already_exist(self):
        m = Masters(self.driver)
        m.verify_rate_already_exists()

    def test_rate_added_successfully(self):
        m = Masters(self.driver)
        m.verify_rate_added_successfully()