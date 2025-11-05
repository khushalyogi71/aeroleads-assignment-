# LinkedIn Profile Scraper

A Python-based LinkedIn profile scraper using Selenium for web automation. This tool extracts profile information including name, headline, location, company, about section, experiences, and education.

## ⚠️ Important Legal Notice

**This scraper is for educational purposes only.**

- Scraping LinkedIn may violate LinkedIn's Terms of Service
- Use only with test accounts and public data
- Keep scraping volume low
- Respect rate limits and robots.txt
- Do not use for commercial purposes without proper authorization
- Use at your own risk

## Features

- Extracts profile data: name, headline, location, current company, about, experiences, education
- Optional LinkedIn login support
- Rate limiting with random delays (3-6 seconds between requests)
- Robust error handling with try/except blocks
- Randomized user agents to avoid detection
- CSV output format
- Headless mode support

## Prerequisites

- Python 3.8 or higher
- Google Chrome browser installed
- ChromeDriver (automatically managed by webdriver-manager)

## Installation

1. Clone the repository and navigate to this folder:
```bash
cd 1-linkedin-scraper
```

2. Create a virtual environment:
```bash
python -m venv venv
```

3. Activate the virtual environment:

**On Windows:**
```bash
venv\Scripts\activate
```

**On macOS/Linux:**
```bash
source venv/bin/activate
```

4. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

1. Prepare your profile URLs file (`profiles.txt`):
   - Add one LinkedIn profile URL per line
   - Lines starting with `#` are treated as comments
   - See `profiles.txt` for example format

2. (Optional) Set up login credentials:
   - If you need to login, modify `scraper.py` main function:
     ```python
     login_email = "your-test-email@example.com"
     login_password = "your-test-password"
     ```
   - Or use environment variables (recommended for security)

3. Run the scraper:
```bash
python scraper.py
```

4. Check the output:
   - Results are saved to `profiles.csv`
   - Each row contains one profile's data

## Configuration

### Running in headless mode

In `scraper.py`, change:
```python
scraper = LinkedInScraper(headless=True)
```

### Adjusting rate limits

Modify the delay range in the `scrape_profiles` method:
```python
delay = random.uniform(5, 10)  # Wait 5-10 seconds between requests
```

## Output Format

The scraper generates a CSV file (`profiles.csv`) with the following columns:

- `profile_url`: The LinkedIn profile URL
- `name`: Full name
- `headline`: Professional headline/title
- `location`: Geographic location
- `current_company`: Current company name
- `about`: About/bio section
- `experiences`: Work experiences (pipe-separated)
- `education`: Education history (pipe-separated)
- `error`: Any errors encountered during scraping

## Sample Data

A sample `profiles.txt` file is included with 20 example LinkedIn profile URLs. Replace these with actual profile URLs you have permission to scrape.

## Troubleshooting

### ChromeDriver issues
- The webdriver-manager should automatically download the correct ChromeDriver
- Ensure Chrome browser is up to date
- If issues persist, manually download ChromeDriver from https://chromedriver.chromium.org/

### Login failures
- LinkedIn may require additional verification (CAPTCHA, 2FA)
- Consider using the scraper without login for public profiles
- Use a test account specifically for scraping

### Empty results
- LinkedIn's HTML structure may have changed - update CSS selectors in `scrape_profile` method
- Some profiles may require login to view full details
- Check if the profile URL is accessible in a regular browser

### Rate limiting
- If you get blocked, increase delays between requests
- Reduce the number of profiles scraped per session
- Use rotating proxies for large-scale scraping (advanced)

## Limitations

- Selectors may break if LinkedIn updates their UI
- Requires manual updates if LinkedIn changes their HTML structure
- Not suitable for large-scale scraping without proper infrastructure
- May require login for private profiles

## What's Implemented

✅ Selenium-based web scraping  
✅ Profile data extraction (name, headline, location, company, about, experiences, education)  
✅ CSV output generation  
✅ Error handling and rate limiting  
✅ Optional login functionality  
✅ Headless mode support  
✅ Randomized delays and user agents  

## Future Improvements

- [ ] Support for additional profile fields (skills, recommendations, etc.)
- [ ] Database storage option (SQLite/PostgreSQL)
- [ ] Retry mechanism for failed requests
- [ ] Proxy rotation support
- [ ] Configurable selectors via JSON file
- [ ] Webhook support for real-time notifications
- [ ] Docker containerization

## License

This project is for educational purposes only. Use responsibly and respect LinkedIn's Terms of Service.
