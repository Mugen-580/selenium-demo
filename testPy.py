from selenium import webdriver
import time

driver = webdriver.Chrome()  

driver.get("https://www.python.org")

assert "Python" in driver.title

print("Тест пройден: заголовок содержит 'Python'")

time.sleep(50)  

driver.quit()
