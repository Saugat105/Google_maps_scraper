import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from utils import to_english, extract_emails_from_url

class GoogleMapsScraper:
    def __init__(self):
        options = webdriver.ChromeOptions()

        # ✅ HEADLESS (NO BROWSER UI)
        options.add_argument("--headless=new")
        options.add_argument("--window-size=1920,1080")
        options.add_argument("--disable-gpu")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")

        self.driver = webdriver.Chrome(
            service=Service(ChromeDriverManager().install()),
            options=options
        )

    def search(self, query):
        self.driver.get("https://www.google.com/maps")
        time.sleep(6)

        search_box = self.driver.find_element(By.ID, "searchboxinput")
        search_box.send_keys(query)
        search_box.send_keys(Keys.ENTER)
        time.sleep(6)
    
    def safe_text(self, xpath):
        try:
            return self.driver.find_element(By.XPATH, xpath).text
        except:
            return ""
        
    def safe_attr(self,xpath, attr):
        try:
            return self.driver.find_element(By.XPATH, xpath ).get_attribute(attr)
        except:
            return ""    
    def wait_text(self, xpath, timeout=10):
        try:
            wait = WebDriverWait(self.driver, timeout)
            return wait.until(
                EC.presence_of_element_located((By.XPATH, xpath))
            ).text
        except:
            return ""



    def get_details(self, limit=50):
        results_panel = self.driver.find_element(By.XPATH, '//div[@role="feed"]')
        data = []
        last_height = 0

        while len(data) < limit:
            cards = results_panel.find_elements(
                By.XPATH, './/div[contains(@class,"Nv2PK")]'
            )

            for card in cards:
                try:
                    card.click()
                    time.sleep(4)

                    name = to_english(self.wait_text('//h1[contains(@class,"DUwDvf")]'))

                    address = to_english(self.safe_text('//button[@data-item-id="address"]'))
                    phone = self.safe_text('//button[contains(@data-item-id,"phone")]')
                    website = self.safe_attr('//a[@data-item-id="authority"]', 'href')
                    email = extract_emails_from_url(website)
                    if not name or any(d["Name"] == name for d in data):
                      continue

                    data.append({
                     "Name": name,
                     "Address": address,
                     "Phone": phone,
                     "Website": website,
                     "Email": email
                    })

                    # print(f"""
                    # ✔ {len(data)}
                    # Name    : {name}
                    # Address : {address}
                    # Phone   : {phone}
                    # Website : {website}
                    # Email   : {email}
                    # -----------------------------------
                    # """)
                    
                    print(f"Scraped {len(data)}/{limit}")


                    if len(data) >= limit:
                     break

                except:
                 continue

                

            self.driver.execute_script(
                "arguments[0].scrollTop = arguments[0].scrollHeight",
                results_panel
            )
            time.sleep(3)

            new_height = self.driver.execute_script(
                "return arguments[0].scrollHeight", results_panel
            )

            if new_height == last_height:
                break
            last_height = new_height

        return data

    def close(self):
        self.driver.quit()
