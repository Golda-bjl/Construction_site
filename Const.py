from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
import time

driver=webdriver.Chrome()
driver.get("https://construction-ai-5at9.onrender.com/")
driver.maximize_window()
service=Service("Path")
print("Homepage Loaded successfully")

Name=driver.find_element(By.CSS_SELECTOR,"input[type='text']").send_keys("Selvi")
Phone=driver.find_element(By.CSS_SELECTOR,"input[type='tel']").send_keys("9629466940")

Residential=driver.find_element(By.CSS_SELECTOR,".form-select")
select=Select(Residential)
select.select_by_visible_text("Residential")
time.sleep(1)

location = Select(driver.find_element(By.XPATH, "//label[text()='Location']/following-sibling::select"))
location.select_by_visible_text("Salem")
time.sleep(1)

bk=driver.find_element(By.CLASS_NAME,"btn-book").click()
time.sleep(3)
print("Booked Successfully")

element = driver.find_element(By.ID, "navbar")
if element.is_enabled():
    print("The Free Consultation is enabled.")
    element.click()
else:
    print("The Free Consultation is disabled.")

ai=driver.find_element(By.ID,"aiAgentBtn").click()
time.sleep(3)
     
chat=driver.find_element(By.ID,"aiChatInput").send_keys("Hai.")
time.sleep(1)
send=driver.find_element(By.ID,"aiSendBtn").click()
time.sleep(3)
ai=driver.find_element(By.ID,"aiAgentBtn").click()

WebDriverWait(driver,10).until(EC.element_to_be_clickable((By.LINK_TEXT,"Services"))).click()
print("Services page loaded")
current_url = driver.execute_script("return window.location.href;")
print(f"service link:,{driver.current_url}")

driver.execute_script("window.scrollTo(0,500)")
Get=driver.find_element(By.CLASS_NAME,"btn")
time.sleep(1)
print("Viewed")

driver.execute_script("window.scrollTo(500,1000)")
la=driver.find_element(By.XPATH, "//button[text()='Discuss Your Project']")
time.sleep(1)
print("Seen")

driver.execute_script("window.scrollTo(0,-1000)")
time.sleep(1)
Projects=driver.find_element(By.XPATH,"//a[contains(@href,'/projects/')]").click()
time.sleep(3)
print("Projects page loaded")

button=driver.find_element(By.XPATH,"//button[contains(@data-filter,'commercial')]").click()
driver.execute_script("window.scrollTo(0,500)")
time.sleep(1)
print("Commercial Image")

driver.execute_script("window.scrollTo(0,0)")
abt=driver.find_element(By.XPATH,"//a[contains(@href,'/about/')]").click()
time.sleep(3)
driver.execute_script("window.scrollTo(0, document.body.scrollHeight)")
time.sleep(1)
driver.execute_script("window.scrollTo(0, 0)")
time.sleep(3)
print("Scrolled Down and Scrolled Up")

cnt=driver.find_element(By.XPATH,"//a[contains(@href,'/contact/')]").click()
driver.execute_script("window.scrollTo(0, 500)")
time.sleep(1)
nme=driver.find_element(By.ID,"id_name").send_keys("Selvi")
time.sleep(2)
mail=driver.find_element(By.ID,"id_email").send_keys("gnanaselvi@gmail.com")
time.sleep(2)
phn=driver.find_element(By.ID,"id_phone").send_keys("9629466940")
time.sleep(2)
Commercial=driver.find_element(By.ID,"id_project_type")
select=Select(Commercial)
select.select_by_visible_text("Commercial")
time.sleep(2)
Salem=driver.find_element(By.ID,"id_location")
select=Select(Salem)
select.select_by_visible_text("Salem")
time.sleep(2)
msg=driver.find_element(By.ID,"id_message").send_keys("I need a drawing of 3 floors Hotel structure.")
driver.execute_script("window.scrollTo(500,1000)")
msg=driver.find_element(By.XPATH,"//button[@class='submit-btn']").click()
time.sleep(3)
alert=driver.find_element(By.CSS_SELECTOR,"div.alert.alert--success")
print("Alert text:",alert.text)

home=driver.find_element(By.LINK_TEXT,"Home").click()
time.sleep(2)

driver.quit()