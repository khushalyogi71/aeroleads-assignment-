"""
LinkedIn Profile Scraper
IMPORTANT: This scraper is for educational purposes only.
Scraping LinkedIn may violate LinkedIn's Terms of Service.
Use test accounts and public data only. Keep volume low.
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from webdriver_manager.chrome import ChromeDriverManager
import csv
import time
import random
import sys

class LinkedInScraper:
    def __init__(self, headless=False):
        """Initialize the scraper with Chrome driver."""
        chrome_options = webdriver.ChromeOptions()
        if headless:
            chrome_options.add_argument('--headless')
        chrome_options.add_argument('--no-sandbox')
        chrome_options.add_argument('--disable-dev-shm-usage')
        chrome_options.add_argument('--disable-blink-features=AutomationControlled')
        chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
        chrome_options.add_experimental_option('useAutomationExtension', False)
        
        # Randomize user agent
        user_agents = [
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        ]
        chrome_options.add_argument(f'user-agent={random.choice(user_agents)}')
        
        service = Service(ChromeDriverManager().install())
        self.driver = webdriver.Chrome(service=service, options=chrome_options)
        self.wait = WebDriverWait(self.driver, 10)
        
    def safe_find_element(self, by, value, default=""):
        """Safely find an element and return text or default value."""
        try:
            element = self.driver.find_element(by, value)
            return element.text.strip()
        except NoSuchElementException:
            return default
    
    def safe_find_elements(self, by, value):
        """Safely find multiple elements."""
        try:
            return self.driver.find_elements(by, value)
        except NoSuchElementException:
            return []
    
    def login(self, email, password):
        """Login to LinkedIn (use test account only)."""
        try:
            self.driver.get("https://www.linkedin.com/login")
            time.sleep(2)
            
            email_field = self.wait.until(EC.presence_of_element_located((By.ID, "username")))
            password_field = self.driver.find_element(By.ID, "password")
            
            email_field.send_keys(email)
            password_field.send_keys(password)
            
            login_button = self.driver.find_element(By.XPATH, "//button[@type='submit']")
            login_button.click()
            
            time.sleep(3)
            return True
        except Exception as e:
            print(f"Login failed: {e}")
            return False
    
    def scrape_profile(self, profile_url):
        """Scrape a single LinkedIn profile."""
        try:
            self.driver.get(profile_url)
            time.sleep(random.uniform(2, 4))  # Random delay to avoid detection
            
            # Extract profile data
            profile_data = {
                'profile_url': profile_url,
                'name': self.safe_find_element(By.TAG_NAME, "h1"),
                'headline': self.safe_find_element(By.CSS_SELECTOR, ".text-body-medium.break-words"),
                'location': self.safe_find_element(By.CSS_SELECTOR, ".text-body-small.inline.t-black--light.break-words"),
                'about': self.safe_find_element(By.CSS_SELECTOR, ".inline-show-more-text"),
            }
            
            # Try alternative selectors if main ones fail
            if not profile_data['name']:
                profile_data['name'] = self.safe_find_element(By.CSS_SELECTOR, "h1.text-heading-xlarge")
            
            if not profile_data['headline']:
                profile_data['headline'] = self.safe_find_element(By.CSS_SELECTOR, ".text-body-medium")
            
            # Extract current company from experience section
            try:
                experience_section = self.driver.find_element(By.ID, "experience")
                current_company = self.safe_find_element(By.CSS_SELECTOR, ".t-14.t-normal span[aria-hidden='true']")
                profile_data['current_company'] = current_company
            except:
                profile_data['current_company'] = ""
            
            # Extract experiences
            experiences = []
            try:
                exp_elements = self.safe_find_elements(By.CSS_SELECTOR, ".pvs-list__outer-container .pvs-entity")
                for exp in exp_elements[:5]:  # Limit to 5 experiences
                    try:
                        title = exp.find_element(By.CSS_SELECTOR, ".t-14.t-bold span[aria-hidden='true']").text
                        company = exp.find_element(By.CSS_SELECTOR, ".t-14.t-normal span[aria-hidden='true']").text
                        experiences.append(f"{title} at {company}")
                    except:
                        pass
            except:
                pass
            profile_data['experiences'] = " | ".join(experiences)
            
            # Extract education
            education_list = []
            try:
                edu_elements = self.safe_find_elements(By.CSS_SELECTOR, "#education ~ * .pvs-entity")
                for edu in edu_elements[:3]:  # Limit to 3 education entries
                    try:
                        school = edu.find_element(By.CSS_SELECTOR, ".t-14.t-bold span[aria-hidden='true']").text
                        education_list.append(school)
                    except:
                        pass
            except:
                pass
            profile_data['education'] = " | ".join(education_list)
            
            return profile_data
            
        except Exception as e:
            print(f"Error scraping {profile_url}: {e}")
            return {
                'profile_url': profile_url,
                'name': '',
                'headline': '',
                'location': '',
                'current_company': '',
                'about': '',
                'experiences': '',
                'education': '',
                'error': str(e)
            }
    
    def scrape_profiles(self, profile_urls, output_file='profiles.csv', login_email=None, login_password=None):
        """Scrape multiple profiles from a list of URLs."""
        # Login if credentials provided
        if login_email and login_password:
            print("Logging in to LinkedIn...")
            if not self.login(login_email, login_password):
                print("Warning: Login failed. Continuing without login (may have limited access).")
        
        # Open CSV file for writing
        fieldnames = ['profile_url', 'name', 'headline', 'location', 'current_company', 
                     'about', 'experiences', 'education', 'error']
        
        with open(output_file, 'w', newline='', encoding='utf-8') as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()
            
            for i, url in enumerate(profile_urls, 1):
                print(f"Scraping profile {i}/{len(profile_urls)}: {url}")
                profile_data = self.scrape_profile(url)
                writer.writerow(profile_data)
                
                # Rate limiting: wait between requests
                if i < len(profile_urls):
                    delay = random.uniform(3, 6)
                    print(f"Waiting {delay:.1f} seconds before next request...")
                    time.sleep(delay)
        
        print(f"\nScraping complete! Results saved to {output_file}")
    
    def close(self):
        """Close the browser."""
        self.driver.quit()


def main():
    """Main function to run the scraper."""
    print("=" * 60)
    print("LinkedIn Profile Scraper")
    print("IMPORTANT: Educational use only. Respect LinkedIn ToS.")
    print("=" * 60)
    
    # Read profile URLs from file
    try:
        with open('profiles.txt', 'r') as f:
            profile_urls = [line.strip() for line in f if line.strip() and not line.startswith('#')]
    except FileNotFoundError:
        print("Error: profiles.txt not found!")
        print("Please create profiles.txt with one LinkedIn profile URL per line.")
        sys.exit(1)
    
    if not profile_urls:
        print("Error: No profile URLs found in profiles.txt!")
        sys.exit(1)
    
    print(f"Found {len(profile_urls)} profile URLs to scrape.\n")
    
    # Optional: Login credentials (use environment variables or leave None)
    # For testing, you can create a .env file or pass via command line
    login_email = None  # Set to your test account email if needed
    login_password = None  # Set to your test account password if needed
    
    # Initialize scraper
    scraper = LinkedInScraper(headless=False)  # Set to True for headless mode
    
    try:
        scraper.scrape_profiles(profile_urls, 'profiles.csv', login_email, login_password)
    finally:
        scraper.close()


if __name__ == "__main__":
    main()
