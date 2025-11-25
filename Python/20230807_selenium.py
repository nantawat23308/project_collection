from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://www.set.or.th/th/market/product/stock/quote/AOT/price")


def get_func():
    price = driver.find_element(By.XPATH, '//*[@id="__layout"]/div/div[2]/div[1]/div[5]/div[2]/div[2]/div[3]/h1').text
    driver.refresh()
    return price


print(get_func())
time.sleep(5)
print(get_func())


