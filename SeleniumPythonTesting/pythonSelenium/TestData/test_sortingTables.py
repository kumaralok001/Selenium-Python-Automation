import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By


def test_sort(browserInstance):
    driver = browserInstance
    browserSortedVeggieList = []
    driver.get("https://rahulshettyacademy.com/seleniumPractise/#/offers")

    # click on column header
    driver.find_element(By.XPATH, "//span[text()='Veg/fruit name']").click()

    # Collect all veggie names -> BrowserSortedVeggieList
    veggieWebElements = driver.find_elements(By.XPATH, "//tr/td[1]")
    for element in veggieWebElements:
        browserSortedVeggieList.append(element.text)

    originalBrowserSortedVeggieList = browserSortedVeggieList.copy()

    # Sort this BrowserSortedVeggieList -> newSortedList
    browserSortedVeggieList.sort()

    # BrowserSortedVeggieList == newSortedList

    assert browserSortedVeggieList == originalBrowserSortedVeggieList





