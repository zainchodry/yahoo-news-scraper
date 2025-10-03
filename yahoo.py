import csv
import time
import pandas as pd
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, WebDriverException

options = Options()
options.add_argument("--headless=new")  
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("--disable-gpu")
options.add_argument("--window-size=1920,1080")
options.add_argument("--disable-blink-features=AutomationControlled")
options.add_argument("--disable-extensions")
options.add_argument("--disable-software-rasterizer")
options.add_argument("--disable-background-timer-throttling")
options.add_argument("--disable-backgrounding-occluded-windows")
options.add_argument("--disable-renderer-backgrounding")


service = Service("/usr/local/bin/chromedriver")



def scrape_yahoo():
    driver = None
    try:
        print("🌐 Opening Yahoo...")

        driver = webdriver.Chrome(service=service, options=options)
        driver.set_page_load_timeout(120)
        driver.get("https://www.yahoo.com/")


        WebDriverWait(driver, 40).until(
            EC.presence_of_all_elements_located((By.CSS_SELECTOR, "li.js-stream-content"))
        )



        articles = driver.find_elements(By.CSS_SELECTOR, "li.js-stream-content")
        results = []

        for article in articles:
            try:
                title = article.find_element(By.CSS_SELECTOR, "h3").text.strip()
                url = article.find_element(By.CSS_SELECTOR, "a").get_attribute("href")


                try:
                    header = article.find_element(By.CSS_SELECTOR, "span.Fz\\(12px\\)").text.strip()
                except:
                    header = "N/A"

                try:
                    description = article.find_element(By.CSS_SELECTOR, "p").text.strip()
                except:
                    description = "N/A"

                try:
                    comment = article.find_element(By.CSS_SELECTOR, "span.C\\(--battleship\\)").text.strip()
                except:
                    comment = "N/A"

                try:
                    timee = article.find_element(By.CSS_SELECTOR, "span.stream-read-time").text.strip()
                except:
                    timee = "N/A"

                results.append({
                    "title": title,
                    "url": url,
                    "header": header,
                    "description": description,
                    "comment": comment,
                    "time": timee
                })
            except:
                continue

        print(f"✅ Scraped {len(results)} news articles.")
        keys = ["title", "url", "header", "description", "comment", "time"]


        with open("yahoo_news.csv", "w", newline="", encoding="utf-8") as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=keys)
            writer.writeheader()
            writer.writerows(results)


        df = pd.DataFrame(results)
        df.to_excel("yahoo_news.xlsx", index=False, engine="openpyxl")

        print("💾 Results saved in yahoo_news.csv and yahoo_news.xlsx")

    except TimeoutException:
        print("❌ Timeout: Yahoo took too long to load.")
    except WebDriverException as e:
        print(f"❌ WebDriver Error: {e}")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
    finally:
        if driver:
            driver.quit()
        print("🔚 Scraping finished.")

        
if __name__ == "__main__":
    scrape_yahoo()
