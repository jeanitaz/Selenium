from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By
import time

#service = Service(executable_path="msedgedriver.exe")
service = Service()
driver = webdriver.Edge(service=service)

driver.get("https://www.saucedemo.com/")
time.sleep(2)

#username_input = driver.find_element(By.ID, "user-name")
#username_input = driver.find_element(By.ID, "form_input")
#username_input = driver.find_element(By.XPATH, "/html/body/div/div/div[2]/div/div/div/form/div/input")
username_input = driver.find_element(By.XPATH, "//input[@placeholder='Username']")
username_input.send_keys("standard_user")


time.sleep(10) 