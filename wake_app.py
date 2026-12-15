import os
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from selenium.common.exceptions import TimeoutException


def get_urls():
    raw = os.environ.get("STREAMLIT_APP_URLS", "")
    urls = [u.strip() for u in raw.split(",") if u.strip()]
    if not urls:
        raise ValueError("STREAMLIT_APP_URLS is empty or not set.")
    return urls


def wake_one(driver, url):
    print(f"Opening {url} ...")
    driver.get(url)

    wait = WebDriverWait(driver, 20)
    try:
        button = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//button[contains(text(),'Yes, get this app back up')]")
            )
        )
        print(f"Wake-up button found for {url}. Clicking...")
        button.click()
        time.sleep(8)
        print(f"Clicked wake-up button for {url} ✅")
    except TimeoutException:
        print(f"No wake-up button found for {url}. Assuming app is already awake ✅")


def main():
    urls = get_urls()

    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument("--window-size=1920,1080")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options,
    )

    try:
        for url in urls:
            try:
                wake_one(driver, url)
            except Exception as e:
                print(f"Error while processing {url}: {e}")
    finally:
        driver.quit()
        print("All done.")


if __name__ == "__main__":
    main()
