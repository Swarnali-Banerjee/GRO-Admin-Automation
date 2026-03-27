import time
from selenium import webdriver
import pytest
# from selenium.webdriver.chrome.service import Service
# from webdriver.chrome import ChromeDriverManager


@pytest.fixture(scope="class")
def setup(request):

    driver = webdriver.Chrome()

    # Step 1 — Open the website
    driver.get("https://gro-devadmin.letsgro.co/")
    time.sleep(2)

    # Step 2 — Insert LocalStorage values
    authDetails_value = """{
      "erpDetails": [
        {
          "userName": null,
          "password": null,
          "EmployeeCode": "GDP00675",
          "EmployeeName": "THIRUMALMANI L",
          "ReportingTo": "GDP00484",
          "ReportingName": "BSS NARAYAN",
          "EmailID": "thirumalmani.l@letsgro.co",
          "MobileNo": "7708679752",
          "Message": "Success",
          "flag": null,
          "Zone": "CORPORATE",
          "Role": "IT DEVELOPER"
        }
      ],
      "user": {
        "userId": "5226f5a7-55d7-43ff-88e4-28c8bc6d73e8",
        "empId": 675,
        "vendorId": null,
        "userName": "THIRUMALMANI L",
        "email": "thirumalmani.l@letsgro.co",
        "roles": [
          {
            "roleId": "d8109e02-a60f-43c4-afb6-cb367a73206b",
            "roleName": "Super Admin",
            "group": "Freight App",
            "permissions": [
              {
                "privilege": "Customer Management",
                "subPrivilege": "Vehicles",
                "permission": "Active/Inactive Status"
              },
              {
                "privilege": "Customer Management",
                "subPrivilege": "Vehicles",
                "permission": "View"
              },
              {
                "privilege": "Customer Management",
                "subPrivilege": "Vehicles",
                "permission": "Delete"
              },
              {
                "privilege": "Customer Management",
                "subPrivilege": "Vehicles",
                "permission": "Edit"
              },
              {
                "privilege": "Customer Management",
                "subPrivilege": "Vehicles",
                "permission": "Create"
              },
              {
                "privilege": "Customer Management",
                "subPrivilege": "Credit Check",
                "permission": "Edit"
              },
              {
                "privilege": "Customer Management",
                "subPrivilege": "Credit Check",
                "permission": "Create"
              },
              {
                "privilege": "Customer Management",
                "subPrivilege": "Credit Check",
                "permission": "View"
              },
              {
                "privilege": "Customer Management",
                "subPrivilege": "Customer List",
                "permission": "Create"
              },
              {
                "privilege": "Customer Management",
                "subPrivilege": "Customer List",
                "permission": "Deactivate"
              },
              {
                "privilege": "Customer Management",
                "subPrivilege": "Customer List",
                "permission": "Delete/Archive"
              },
              {
                "privilege": "Customer Management",
                "subPrivilege": "Customer List",
                "permission": "Edit"
              },
              {
                "privilege": "Customer Management",
                "subPrivilege": "Customer List",
                "permission": "View"
              },
              {
                "privilege": "Customer Management",
                "subPrivilege": "Address Book",
                "permission": "Delete"
              },
              {
                "privilege": "Customer Management",
                "subPrivilege": "Address Book",
                "permission": "Edit"
              },
              {
                "privilege": "Customer Management",
                "subPrivilege": "Address Book",
                "permission": "Create"
              },
              {
                "privilege": "Customer Management",
                "subPrivilege": "Address Book",
                "permission": "View"
              },
              {
                "privilege": "Customer Management",
                "subPrivilege": "Drivers",
                "permission": "Edit"
              },
              {
                "privilege": "Customer Management",
                "subPrivilege": "Drivers",
                "permission": "Active/Inactive Status"
              },
              {
                "privilege": "Customer Management",
                "subPrivilege": "Drivers",
                "permission": "View"
              },
              {
                "privilege": "Customer Management",
                "subPrivilege": "Drivers",
                "permission": "Create"
              },
              {
                "privilege": "Customer Management",
                "subPrivilege": "Drivers",
                "permission": "Delete"
              },
              {
                "privilege": "Customer Management",
                "subPrivilege": "KYC details",
                "permission": "Approve Kyc"
              },
              {
                "privilege": "Customer Management",
                "subPrivilege": "KYC details",
                "permission": "Reject Kyc"
              },
              {
                "privilege": "Customer Management",
                "subPrivilege": "Preferences",
                "permission": "View"
              },
              {
                "privilege": "Customer Management",
                "subPrivilege": "Preferences",
                "permission": "Edit"
              },
              {
                "privilege": "Load Management",
                "subPrivilege": "Damages and Shortages",
                "permission": "Approve"
              },
              {
                "privilege": "Load Management",
                "subPrivilege": "Damages and Shortages",
                "permission": "Delete"
              },
              {
                "privilege": "Load Management",
                "subPrivilege": "Damages and Shortages",
                "permission": "Reject"
              },
              {
                "privilege": "Load Management",
                "subPrivilege": "Damages and Shortages",
                "permission": "Edit"
              },
              {
                "privilege": "Load Management",
                "subPrivilege": "Damages and Shortages",
                "permission": "View"
              },
              {
                "privilege": "Load Management",
                "subPrivilege": "Damages and Shortages",
                "permission": "Create"
              },
              {
                "privilege": "Load Management",
                "subPrivilege": "Loads",
                "permission": "Assist Booking"
              },
              {
                "privilege": "Load Management",
                "subPrivilege": "Loads",
                "permission": "Create"
              },
              {
                "privilege": "Load Management",
                "subPrivilege": "Loads",
                "permission": "Delete"
              },
              {
                "privilege": "Load Management",
                "subPrivilege": "Loads",
                "permission": "Edit quoted Price"
              },
              {
                "privilege": "Load Management",
                "subPrivilege": "Loads",
                "permission": "Edit"
              },
              {
                "privilege": "Load Management",
                "subPrivilege": "Loads",
                "permission": "View In Transit Loads"
              },
              {
                "privilege": "Load Management",
                "subPrivilege": "Loads",
                "permission": "View POD Dispatch Loads"
              },
              {
                "privilege": "Load Management",
                "subPrivilege": "Loads",
                "permission": "View Unloading Loads"
              },
              {
                "privilege": "Load Management",
                "subPrivilege": "Loads",
                "permission": "View KYC Pending Loads"
              },
              {
                "privilege": "Load Management",
                "subPrivilege": "Loads",
                "permission": "View Assigned Loads"
              },
              {
                "privilege": "Load Management",
                "subPrivilege": "Loads",
                "permission": "View Completed Loads"
              },
              {
                "privilege": "Load Management",
                "subPrivilege": "Loads",
                "permission": "View Loading Loads"
              },
              {
                "privilege": "Load Management",
                "subPrivilege": "Loads",
                "permission": "View Matching Loads"
              },
              {
                "privilege": "Load Management",
                "subPrivilege": "Loads",
                "permission": "View Confirmed Loads"
              },
              {
                "privilege": "Load Management",
                "subPrivilege": "Loads",
                "permission": "View Unserviced Loads"
              },
              {
                "privilege": "Load Management",
                "subPrivilege": "POD Dispatch",
                "permission": "View"
              },
              {
                "privilege": "Load Management",
                "subPrivilege": "POD Dispatch",
                "permission": "Edit POD Courier Link"
              },
              {
                "privilege": "Load Management",
                "subPrivilege": "Settlements",
                "permission": "Create"
              },
              {
                "privilege": "Load Management",
                "subPrivilege": "Settlements",
                "permission": "Approve"
              },
              {
                "privilege": "Load Management",
                "subPrivilege": "Settlements",
                "permission": "View"
              },
              {
                "privilege": "Load Management",
                "subPrivilege": "Settlements",
                "permission": "Reject"
              },
              {
                "privilege": "Load Management",
                "subPrivilege": "Settlements",
                "permission": "Edit"
              },
              {
                "privilege": "Load Management",
                "subPrivilege": "Tracking",
                "permission": "Edit Driver Location"
              },
              {
                "privilege": "Load Management",
                "subPrivilege": "Tracking",
                "permission": "View"
              },
              {
                "privilege": "Load Management",
                "subPrivilege": "Trip Details",
                "permission": "Hold / Release unloading"
              },
              {
                "privilege": "Load Management",
                "subPrivilege": "Documents",
                "permission": "Approve Docs"
              },
              {
                "privilege": "Load Management",
                "subPrivilege": "Documents",
                "permission": "Download"
              },
              {
                "privilege": "Load Management",
                "subPrivilege": "Documents",
                "permission": "Upload"
              },
              {
                "privilege": "Load Management",
                "subPrivilege": "Consignee",
                "permission": "Create consignee"
              },
              {
                "privilege": "Load Management",
                "subPrivilege": "Consignee",
                "permission": "Edit Consignee"
              },
              {
                "privilege": "Load Management",
                "subPrivilege": "Consignee",
                "permission": "View"
              },
              {
                "privilege": "Masters",
                "subPrivilege": "Margin Master",
                "permission": "Edit"
              },
              {
                "privilege": "Masters",
                "subPrivilege": "Margin Master",
                "permission": "View"
              },
              {
                "privilege": "Masters",
                "subPrivilege": "Platform Fee Master",
                "permission": "View"
              },
              {
                "privilege": "Masters",
                "subPrivilege": "Rate Master",
                "permission": "Bulk Upload"
              },
              {
                "privilege": "Masters",
                "subPrivilege": "Rate Master",
                "permission": "Create"
              },
              {
                "privilege": "Masters",
                "subPrivilege": "Rate Master",
                "permission": "Edit"
              },
              {
                "privilege": "Masters",
                "subPrivilege": "Rate Master",
                "permission": "View"
              },
              {
                "privilege": "Dashboard",
                "subPrivilege": "Dashboard",
                "permission": "View"
              },
              {
                "privilege": "User Management",
                "subPrivilege": "Role Management",
                "permission": "Create"
              },
              {
                "privilege": "User Management",
                "subPrivilege": "Role Management",
                "permission": "Delete"
              },
              {
                "privilege": "User Management",
                "subPrivilege": "Role Management",
                "permission": "Edit"
              },
              {
                "privilege": "User Management",
                "subPrivilege": "Role Management",
                "permission": "View"
              },
              {
                "privilege": "User Management",
                "subPrivilege": "Permissions",
                "permission": "View"
              },
              {
                "privilege": "User Management",
                "subPrivilege": "Users",
                "permission": "Edit"
              },
              {
                "privilege": "User Management",
                "subPrivilege": "Users",
                "permission": "View"
              }
            ]
          },
          {
            "roleId": "82ba44ce-43b2-46a6-8ed4-b36bb3cfab32",
            "roleName": "Zonal Admin",
            "group": "Freight App",
            "permissions": [
              {
                "privilege": "Customer Management",
                "subPrivilege": "Address Book",
                "permission": "View"
              }
            ]
          },
          {
            "roleId": "881680c5-4c7d-42ee-8f55-ccb70c63f068",
            "roleName": "RSA Executive",
            "group": "RSA App",
            "permissions": [
              {
                "privilege": "RSA Management",
                "subPrivilege": "Businesses",
                "permission": "Create"
              },
              {
                "privilege": "RSA Management",
                "subPrivilege": "Businesses",
                "permission": "View"
              }
            ]
          }
        ]
      },
      "access": {
        "refresh_token": "r8gTVK10F0kOvMETysP0dhG9K8vROCPp",
        "expires_in": 7200,
        "token_type": "bearer",
        "access_token": "l9FubC289own8lfgRs9jgPJxLO13cjEr"
      }
    }"""  # copy from LocalStorage

    driver.execute_script("window.localStorage.setItem('auth', 'true');")
    driver.execute_script("window.localStorage.setItem('authDetails', arguments[0]);", authDetails_value)


    driver.refresh()
    driver.maximize_window()

    request.cls.driver = driver

    yield

    driver.quit()

@pytest.fixture(scope="session")
def shared_data():
    return {}
