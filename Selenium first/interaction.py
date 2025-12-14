from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys


chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach",True)

driver = webdriver.Chrome(options=chrome_options)
driver.get("http://secure-retreat-92358.herokuapp.com/")

first_name = driver.find_element(By.NAME, "fName")
first_name.send_keys("RRRRRRRR")

last_name = driver.find_element(By.NAME, "lName")
last_name.send_keys("KKKKKKKK")

email = driver.find_element(By.NAME, "email")
email.send_keys("RKRKRK@dmcsd.com")

signup_button = driver.find_element(By.CSS_SELECTOR, "form button")
signup_button.click()

#WIKIPEDIA PAGE CODE
# total_articles = driver.find_element(By.CSS_SELECTOR, value="#articlecount a")
#
# all_portal = driver.find_element(By.LINK_TEXT, value="Content portals")
#
# search_button = driver.find_element(By.CSS_SELECTOR, value="#p-search a")
# search_button.click()
#
# search = driver.find_element(By.NAME, value="search")
# search.send_keys("Python", Keys.ENTER)


# driver.quit()