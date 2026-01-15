from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import json
import time

def scrape_linkedin_people():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )

    print("👉 Please login manually to LinkedIn")
    driver.get("https://www.linkedin.com/company/gohypemedia/people/")
    time.sleep(30)  # manual login + captcha time

    employees = []

    try:
        cards = driver.find_elements(By.CSS_SELECTOR, "li.org-people-profile-card")
        for card in cards[:20]:  
            try:
                name = card.find_element(By.TAG_NAME, "h2").text
                title = card.find_element(By.CLASS_NAME, "artdeco-entity-lockup__subtitle").text
                link = card.find_element(By.TAG_NAME, "a").get_attribute("href")

                employees.append({
                    "name": name,
                    "title": title,
                    "profile_url": link
                })
            except:
                continue
    except:
        print("Scraping blocked, using mock data")

    driver.quit()

    if not employees:
        with open("mock_employees.json", "r") as f:
            employees = json.load(f)

    return employees
