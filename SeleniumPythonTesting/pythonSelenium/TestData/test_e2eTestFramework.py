import os
import sys
import time

import json

import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from pageObject.ShopPage import ShopPage
from pageObject.login import LoginPage

#pytest -n 2 -m smoke --browser_name firefox --html=reports/report.html

test_data_path = '../data/test_e2eTestFramework.json'
with open(test_data_path) as f:
    test_data = json.load(f)
    test_list = test_data["data"]


#sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
#it will need to mention when system not find the pageObject fie

@pytest.mark.smoke
@pytest.mark.parametrize("test_list_item", test_list)
def test_e2e(browserInstance, test_list_item):
    driver = browserInstance

    loginPage = LoginPage(driver)
    print(loginPage.getTitle())
    shop_page = loginPage.login(test_list_item["userEmail"], test_list_item["userPassword"])
    driver.maximize_window()
    shop_page.add_product_to_cart(test_list_item["productName"])
    print(shop_page.getTitle())
    checkout_confirmation = shop_page.goToCart()
    checkout_confirmation.checkout()
    checkout_confirmation.enter_delivery_address("ind")
    checkout_confirmation.validate_order()
    print(checkout_confirmation.getTitle())


    #driver.find_element(By.CSS_SELECTOR, "a[class*='btn-primary']").click()



    time.sleep(2)