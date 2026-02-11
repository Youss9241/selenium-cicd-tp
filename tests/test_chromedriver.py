from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

chrome_options = Options()
chrome_options.binary_location = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

# Met le chemin vers ChromeDriver 114 que tu as téléchargé
service = Service(r"C:\chemin\vers\chromedriver114.exe")

driver = webdriver.Chrome(service=service, options=chrome_options)
driver.get("https://www.google.com")
print(driver.title)
driver.quit()
