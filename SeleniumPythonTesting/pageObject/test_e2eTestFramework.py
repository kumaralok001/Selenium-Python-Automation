import os
import sys
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from pageObject import checkout_confirmation
from pageObject.ShopPage import ShopPage
from pageObject.login import LoginPage

#sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
#it will need to mention when system not find the pageObject fie

def test_e2e(browserInstance):
    driver = browserInstance

    driver.get("https://rahulshettyacademy.com/loginpagePractise/")
    loginPage = LoginPage(driver)
    shop_page = loginPage.login()
    driver.maximize_window()
    shop_page.add_product_to_cart("Blackberry")
    checkout_confirmation = shop_page.goToCart()
    checkout_confirmation.enter_delivery_address("ind")
    checkout_confirmation.validate_order()



    #driver.find_element(By.CSS_SELECTOR, "a[class*='btn-primary']").click()



    time.sleep(2)
