from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import requests
import logging
import time

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class BrowserAutomation:
    def __init__(self, headless=False):
        self.driver = None
        self.headless = headless
        self.setup_driver()
    
    def setup_driver(self):
        try:
            chrome_options = Options()
            if self.headless:
                chrome_options.add_argument("--headless")
            chrome_options.add_argument("--no-sandbox")
            chrome_options.add_argument("--disable-dev-shm-usage")
            chrome_options.add_argument("--disable-gpu")
            chrome_options.add_argument("--window-size=1920,1080")
            
            self.driver = webdriver.Chrome(options=chrome_options)
            logger.info("Chrome driver initialized")
        except Exception as e:
            logger.error(f"Driver initialization failed: {e}")
            self.driver = None
    
    def search_google(self, query):
        try:
            if not self.driver:
                return False, "Driver not initialized"
            
            url = f"https://www.google.com/search?q={query}"
            self.driver.get(url)
            time.sleep(2)
            
            results = self.driver.find_elements(By.CSS_SELECTOR, "div.g")
            output = []
            for i, result in enumerate(results[:5], 1):
                try:
                    title = result.find_element(By.TAG_NAME, "h3").text
                    link = result.find_element(By.TAG_NAME, "a").get_attribute("href")
                    output.append(f"{i}. {title}\n   {link}")
                except:
                    continue
            
            return True, "\n".join(output) if output else "কোনো রেজাল্ট পাওয়া যায়নি।"
        except Exception as e:
            return False, f"এরর: {str(e)}"
    
    def open_url(self, url):
        try:
            if not self.driver:
                return False, "Driver not initialized"
            
            if not url.startswith("http"):
                url = "https://" + url
            
            self.driver.get(url)
            time.sleep(3)
            
            title = self.driver.title
            return True, f"{title} খুলে দিয়েছি।"
        except Exception as e:
            return False, f"এরর: {str(e)}"
    
    def download_file(self, url, save_path):
        try:
            response = requests.get(url, stream=True)
            with open(save_path, 'wb') as f:
                for chunk in response.iter_content(chunk_size=8192):
                    f.write(chunk)
            return True, f"ডাউনলোড সম্পন্ন: {save_path}"
        except Exception as e:
            return False, f"এরর: {str(e)}"
    
    def get_page_content(self):
        try:
            if not self.driver:
                return False, "Driver not initialized"
            
            return True, self.driver.page_source[:2000]
        except Exception as e:
            return False, f"এরর: {str(e)}"
    
    def close(self):
        if self.driver:
            self.driver.quit()
            logger.info("Browser closed")
    
    def __del__(self):
        self.close()