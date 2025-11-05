# AeroLeads Assignment

This repository contains three independent projects demonstrating web scraping, automated calling, and AI content generation capabilities.

## 📁 Project Structure

```
aeroleads-assignment/
├── 1-linkedin-scraper/      # LinkedIn profile scraper (Python + Selenium)
├── 2-autodialer-rails/      # Automated phone dialer (Ruby on Rails + Twilio)
├── 3-ai-blog-generator/     # AI blog article generator (Python + OpenAI + Sinatra)
├── video/                    # Optional: Video script or slides
└── README.md                 # This file
```

## 🚀 Quick Start

Each project is self-contained with its own README. Navigate to any project folder and follow its specific setup instructions.

### 1. LinkedIn Scraper

A Python-based LinkedIn profile scraper using Selenium for web automation.

**Location:** `1-linkedin-scraper/`

**Quick Run:**
```bash
cd 1-linkedin-scraper
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
python scraper.py
```

**📖 Full Documentation:** See [1-linkedin-scraper/README.md](1-linkedin-scraper/README.md)

**⚠️ Important:** This scraper is for educational purposes only. Scraping LinkedIn may violate LinkedIn's Terms of Service. Use test accounts and public data only.

---

### 2. Autodialer (Rails)

A Ruby on Rails application for automated phone calling using Twilio with background job processing.

**Location:** `2-autodialer-rails/`

**Quick Run:**
```bash
cd 2-autodialer-rails
bundle install
cp .env.example .env  # Edit .env with your Twilio credentials
rails db:create db:migrate
bundle exec sidekiq  # In separate terminal
rails server
```

Visit http://localhost:3000

**📖 Full Documentation:** See [2-autodialer-rails/README.md](2-autodialer-rails/README.md)

**⚠️ Important:** Do not call real personal numbers without permission. Use Twilio test numbers or toll-free numbers for testing.

---

### 3. AI Blog Generator

A Python script to generate blog articles using OpenAI GPT and a Sinatra web app to display them.

**Location:** `3-ai-blog-generator/`

**Quick Run:**
```bash
cd 3-ai-blog-generator

# Python setup
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
export OPENAI_API_KEY='your-key-here'  # Windows: set OPENAI_API_KEY=your-key-here
python generate_articles.py

# Ruby setup (for web interface)
bundle install
ruby app.rb
```

Visit http://localhost:4567

**📖 Full Documentation:** See [3-ai-blog-generator/README.md](3-ai-blog-generator/README.md)

---

## 📋 Prerequisites Summary

### For All Projects:
- Git

### For LinkedIn Scraper:
- Python 3.8+
- Google Chrome
- ChromeDriver (auto-managed)

### For Autodialer:
- Ruby 3.2.0+
- Rails 7.1+
- PostgreSQL
- Redis
- Twilio account

### For Blog Generator:
- Python 3.8+
- Ruby 3.2.0+
- OpenAI API key

## 🔧 Environment Setup

### Python Projects (1 & 3)
```bash
# Create virtual environment
python -m venv venv

# Activate (macOS/Linux)
source venv/bin/activate

# Activate (Windows)
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Ruby Projects (2 & 3)
```bash
# Install gems
bundle install
```

## 📝 Environment Variables

### LinkedIn Scraper
- Optional: LinkedIn login credentials (use test account only)

### Autodialer
- `TWILIO_ACCOUNT_SID` - Your Twilio Account SID
- `TWILIO_AUTH_TOKEN` - Your Twilio Auth Token
- `TWILIO_FROM_NUMBER` - Your Twilio phone number
- `TWILIO_WEBHOOK_URL` - Your webhook URL for TwiML
- `TWILIO_STATUS_CALLBACK_URL` - Your status callback URL
- `REDIS_URL` - Redis connection URL (default: redis://localhost:6379/0)

### Blog Generator
- `OPENAI_API_KEY` - Your OpenAI API key

## 📊 Project Details

### 1. LinkedIn Scraper

**What it does:**
- Scrapes LinkedIn profiles using Selenium
- Extracts: name, headline, location, company, about, experiences, education
- Outputs to CSV file

**Key Features:**
- Rate limiting and random delays
- Error handling
- Optional login support
- Headless mode support

**Tech Stack:**
- Python 3.8+
- Selenium
- webdriver-manager

---

### 2. Autodialer Rails

**What it does:**
- Upload phone numbers (CSV, text, or single entry)
- Queue automated calls via Twilio
- Monitor call status in real-time
- AI prompt interface for voice commands

**Key Features:**
- Background job processing (Sidekiq)
- Dashboard with statistics
- Call logs and history
- AI prompt parsing ("Make a call to 1-800-555-1234")

**Tech Stack:**
- Ruby on Rails 7.1
- PostgreSQL
- Sidekiq (Redis)
- Twilio API

---

### 3. AI Blog Generator

**What it does:**
- Generates blog articles using OpenAI GPT
- Stores articles in SQLite database
- Web interface to browse articles
- Markdown rendering with syntax highlighting

**Key Features:**
- Batch article generation
- Customizable prompts and styles
- RESTful API endpoints
- Responsive web UI

**Tech Stack:**
- Python 3.8+ (article generation)
- OpenAI GPT API
- Ruby/Sinatra (web interface)
- SQLite

## 🎥 Video/Slides

The `video/` folder can contain:
- Video demonstration script
- Presentation slides
- Demo recording
- Setup walkthrough

## 🧪 Testing

Each project includes sample data and test files:

- **LinkedIn Scraper:** `profiles.txt` with sample LinkedIn URLs
- **Autodialer:** `sample_numbers.csv` with test phone numbers
- **Blog Generator:** Sample article titles in `generate_articles.py`

## 📚 Additional Resources

### LinkedIn Scraper
- [Selenium Documentation](https://www.selenium.dev/documentation/)
- [LinkedIn Terms of Service](https://www.linkedin.com/legal/user-agreement)

### Autodialer
- [Twilio Documentation](https://www.twilio.com/docs)
- [Rails Guides](https://guides.rubyonrails.org/)
- [Sidekiq Documentation](https://github.com/sidekiq/sidekiq/wiki)

### Blog Generator
- [OpenAI API Documentation](https://platform.openai.com/docs)
- [Sinatra Documentation](http://sinatrarb.com/documentation.html)

## 🤝 Contributing

This is an assignment repository. For issues or improvements, please follow standard Git workflows.

## ⚖️ Legal & Ethical Considerations

1. **LinkedIn Scraper:**
   - Use only for educational purposes
   - Respect LinkedIn's Terms of Service
   - Use test accounts and public data only
   - Keep scraping volume low

2. **Autodialer:**
   - Comply with telemarketing regulations (TCPA, etc.)
   - Do not call numbers without consent
   - Use test numbers for development
   - Follow Twilio's acceptable use policy

3. **Blog Generator:**
   - Comply with OpenAI's usage policies
   - Ensure generated content is appropriate
   - Review AI-generated content before publishing

## 📄 License

This project is for educational purposes. Each project may have its own licensing considerations based on dependencies and usage.

## 🆘 Troubleshooting

### Common Issues

1. **Python virtual environment not activating:**
   - On Windows, use `venv\Scripts\activate` instead of `venv/bin/activate`
   - Ensure Python is installed and in PATH

2. **Ruby gems not installing:**
   - Update Ruby to 3.2.0 or higher
   - Run `bundle update`

3. **Database connection errors:**
   - Ensure PostgreSQL is running (for Rails app)
   - Check database credentials in config files

4. **API authentication errors:**
   - Verify environment variables are set correctly
   - Check API keys are valid and have sufficient credits

5. **Port already in use:**
   - Change port in application configuration
   - Or stop the process using the port

For project-specific issues, refer to individual project READMEs.

## 📞 Support

For questions about:
- **LinkedIn Scraper:** See `1-linkedin-scraper/README.md`
- **Autodialer:** See `2-autodialer-rails/README.md`
- **Blog Generator:** See `3-ai-blog-generator/README.md`

---

**Happy Coding! 🚀**
