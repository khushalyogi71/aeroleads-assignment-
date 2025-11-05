# Autodialer Rails Application

A Ruby on Rails application for automated phone calling using Twilio. Upload phone numbers, queue calls, and monitor call statuses with an AI-powered prompt interface.

## Features

- 📞 Automated phone calling via Twilio
- 📊 Real-time call dashboard with statistics
- 📤 Upload phone numbers via CSV or paste text
- 🤖 AI prompt interface: "Make a call to 1-800-555-1234"
- ⚙️ Background job processing with Sidekiq
- 📝 Call logs and status tracking
- 🔄 Webhook support for Twilio status updates

## Prerequisites

- Ruby 3.2.0 or higher
- Rails 7.1 or higher
- PostgreSQL
- Redis (for Sidekiq background jobs)
- Twilio account (get one at https://www.twilio.com/)

## Installation

1. Navigate to the project directory:
```bash
cd 2-autodialer-rails
```

2. Install dependencies:
```bash
bundle install
```

3. Set up environment variables:
```bash
copy .env.example .env
```

Edit `.env` and add your Twilio credentials:
```
TWILIO_ACCOUNT_SID=your_account_sid
TWILIO_AUTH_TOKEN=your_auth_token
TWILIO_FROM_NUMBER=+1234567890
TWILIO_WEBHOOK_URL=https://your-domain.com/twilio/voice
TWILIO_STATUS_CALLBACK_URL=https://your-domain.com/twilio/status
REDIS_URL=redis://localhost:6379/0
```

4. Set up the database:
```bash
rails db:create
rails db:migrate
```

5. Start Redis (required for Sidekiq):
```bash
# On macOS with Homebrew:
brew services start redis

# On Linux:
sudo systemctl start redis

# On Windows, download and run Redis from:
# https://github.com/microsoftarchive/redis/releases
```

6. Start Sidekiq (in a separate terminal):
```bash
bundle exec sidekiq
```

7. Start the Rails server:
```bash
rails server
```

8. Visit http://localhost:3000

## Configuration

### Twilio Setup

1. Sign up for a Twilio account at https://www.twilio.com/
2. Get a phone number from Twilio (required for making calls)
3. Get your Account SID and Auth Token from the Twilio Console
4. For webhooks, you'll need to deploy this app or use ngrok for local development:
   ```bash
   ngrok http 3000
   ```
   Then update `TWILIO_WEBHOOK_URL` with your ngrok URL.

### Testing Safely

⚠️ **IMPORTANT**: Do not call real personal numbers without permission!

- Use Twilio's test numbers: https://www.twilio.com/docs/voice/test-credentials
- Use toll-free test numbers (1-800 numbers)
- Use your own phone number for testing
- Always test in a controlled environment

## Usage

### Adding a Single Phone Number

1. Click "Add Phone Number" on the dashboard
2. Enter a phone number (any format accepted)
3. Click "Make Call"
4. The call will be queued and processed by Sidekiq

### Uploading CSV File

1. Create a CSV file with a "phone_number" column:
   ```csv
   phone_number
   +1-234-567-8900
   +1-555-123-4567
   ```
2. Use the "Upload CSV File" option
3. All numbers will be queued automatically

### Pasting Multiple Numbers

1. Use the "Paste Multiple Numbers" option
2. Enter numbers separated by commas, semicolons, or newlines
3. All numbers will be queued

### AI Prompt Feature

1. Use the "AI Voice Prompt" section on the dashboard
2. Type a prompt like: "Make a call to 1-800-555-1234"
3. The system will extract the phone number and queue the call
4. Supports various phone number formats in natural language

## Call Statuses

- **Pending**: Call is queued but not yet initiated
- **Initiated**: Call has been sent to Twilio
- **Ringing**: Phone is ringing
- **Answered**: Call was answered
- **Completed**: Call finished successfully
- **Busy**: Line was busy
- **Failed**: Call failed (invalid number, etc.)
- **No Answer**: Call wasn't answered
- **Canceled**: Call was canceled by user

## API Endpoints

### Make a Call
```
POST /calls
Parameters: phone_number
```

### Upload Numbers
```
POST /calls/upload
Parameters: file (CSV) OR numbers (text)
```

### AI Prompt
```
POST /calls/ai_prompt
Parameters: prompt (JSON)
```

### Twilio Webhooks
```
POST /twilio/voice      # TwiML instructions
POST /twilio/status     # Status callbacks
```

## Project Structure

```
2-autodialer-rails/
├── app/
│   ├── controllers/
│   │   ├── calls_controller.rb    # Main call management
│   │   └── twilio_controller.rb   # Twilio webhooks
│   ├── jobs/
│   │   └── call_job.rb            # Background job for calls
│   ├── models/
│   │   └── call.rb                # Call model
│   └── views/
│       └── calls/                 # Views
├── config/
│   ├── routes.rb                  # Routes
│   └── initializers/
│       └── sidekiq.rb             # Sidekiq config
├── db/
│   └── migrate/                   # Database migrations
└── README.md
```

## Troubleshooting

### Sidekiq not processing jobs
- Ensure Redis is running: `redis-cli ping` (should return "PONG")
- Check Sidekiq logs: `bundle exec sidekiq`
- Verify Sidekiq is using the same Redis URL as Rails

### Twilio calls failing
- Verify all environment variables are set correctly
- Check Twilio console for error details
- Ensure your Twilio account has sufficient balance
- Verify the phone number format is correct

### Webhooks not working locally
- Use ngrok or similar tool to expose localhost
- Update `TWILIO_WEBHOOK_URL` in Twilio console
- Ensure webhook URLs are HTTPS (required by Twilio)

### Database issues
- Run `rails db:reset` to reset database
- Check PostgreSQL is running
- Verify database credentials in `config/database.yml`

## What's Implemented

✅ Rails 7.1 application structure  
✅ Call model with status tracking  
✅ Background job processing with Sidekiq  
✅ Twilio integration for making calls  
✅ CSV upload functionality  
✅ Text paste functionality  
✅ AI prompt interface for natural language  
✅ Webhook handling for call status updates  
✅ Dashboard with statistics  
✅ Call logs and history  

## Future Improvements

- [ ] Call recording and playback
- [ ] Custom TwiML voice messages per call
- [ ] Scheduled calls
- [ ] Call analytics and reporting
- [ ] Multi-user support with authentication
- [ ] Integration with CRM systems
- [ ] SMS follow-up after calls
- [ ] Advanced AI features (call transcription, sentiment analysis)

## License

This project is for educational purposes. Always comply with telemarketing regulations (e.g., TCPA in the US) when making automated calls.
