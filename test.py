from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

chromedriver_path = "/usr/bin/chromedriver"

options = webdriver.ChromeOptions()
options.add_argument('--ignore-certificate-errors')
options.add_argument('--headless')
options.add_argument('--disable-gpu')
options.add_argument('--no-sandbox')
options.add_argument('--window-size=1920x1080')

s = Service(chromedriver_path)
driver = webdriver.Chrome(service=s, options=options)

try:
    # ввод логина
    driver.get("https://qa-stand-login.inzhenerka.tech/login")

    username_input = driver.find_element(By.NAME, "username")
    username_input.send_keys("admin")

    # ввод пароля
    password_input = driver.find_element(By.NAME, "password")
    password_input.send_keys("admin123")

    # нажатие на кнопку
    password_input.send_keys(Keys.RETURN)

    time.sleep(3)

    # Напечатать название страницы после входа
    print(driver.title)

    time.sleep(2)

finally:
    driver.quit()