# AI Blog Generator

A Python script that generates blog articles using OpenAI's GPT API and a simple Ruby/Sinatra web application to display them.

## Features

- 🤖 AI-powered article generation using OpenAI GPT
- 📝 Generates technical articles with code examples
- 💾 Stores articles in SQLite database
- 🌐 Web interface built with Sinatra (Ruby)
- 📄 Markdown rendering with syntax highlighting
- 🎨 Clean, modern UI

## Prerequisites

### For Article Generation (Python):
- Python 3.8 or higher
- OpenAI API key (get one at https://platform.openai.com/)

### For Web Interface (Ruby):
- Ruby 3.2.0 or higher
- Bundler gem

## Installation

1. Navigate to the project directory:
```bash
cd 3-ai-blog-generator
```

2. Set up Python environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

3. Set up Ruby environment:
```bash
bundle install
```

## Configuration

### OpenAI API Key

Set your OpenAI API key as an environment variable:

**On macOS/Linux:**
```bash
export OPENAI_API_KEY='your-api-key-here'
```

**On Windows:**
```bash
set OPENAI_API_KEY=your-api-key-here
```

Or create a `.env` file (make sure to add it to `.gitignore`):
```
OPENAI_API_KEY=your-api-key-here
```

## Usage

### Generating Articles

1. Edit `generate_articles.py` to customize the article titles or use the default list:
```python
titles = [
    "Introduction to Machine Learning",
    "Building RESTful APIs with Python",
    # ... add your titles here
]
```

2. Run the generator:
```bash
python generate_articles.py
```

3. The script will:
   - Generate articles using OpenAI GPT
   - Save them to `blog.db` SQLite database
   - Show progress and summary

### Customizing Article Generation

You can customize the generation in the `generate_from_titles` call:

```python
generator.generate_from_titles(
    titles=titles,
    word_count=700,      # Target word count
    style="technical",    # Writing style
    delay=2              # Seconds between API requests
)
```

**Supported Styles:**
- `technical` - Technical documentation style
- `blog` - Casual blog post style
- `tutorial` - Step-by-step tutorial style
- `explanatory` - Detailed explanation style

### Running the Web Interface

1. Start the Sinatra server:
```bash
ruby app.rb
```

Or using Ruby directly:
```bash
bundle exec ruby app.rb
```

2. Visit http://localhost:4567 in your browser

3. Navigate to:
   - `/` - Home page
   - `/blog` - List all articles
   - `/blog/{slug}` - View individual article

## API Endpoints

The web app also provides JSON API endpoints:

### Get All Posts
```
GET /api/posts
```
Returns JSON array of all posts with id, title, slug, and created_at.

### Get Single Post
```
GET /api/posts/{slug}
```
Returns JSON object with full post details including content.

## File Structure

```
3-ai-blog-generator/
├── generate_articles.py    # Python script to generate articles
├── app.rb                  # Sinatra web application
├── blog.db                 # SQLite database (created automatically)
├── views/
│   ├── index.erb          # Home page
│   ├── blog_index.erb     # Blog listing page
│   ├── post.erb           # Individual article page
│   └── not_found.erb      # 404 error page
├── requirements.txt        # Python dependencies
├── Gemfile                 # Ruby dependencies
└── README.md
```

## Database Schema

The SQLite database has a single table:

```sql
CREATE TABLE posts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    content TEXT NOT NULL,
    slug TEXT UNIQUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

## Customization

### Changing the AI Model

Edit `generate_articles.py`:
```python
generator = BlogGenerator(api_key, model="gpt-4")  # Use GPT-4 instead
```

**Available models:**
- `gpt-4o-mini` - Fast and cost-effective (default)
- `gpt-4o` - More capable, higher cost
- `gpt-4` - High quality, expensive
- `gpt-3.5-turbo` - Fast and cheap

### Modifying Article Prompts

Edit the `generate_article` method in `BlogGenerator` class to change the prompt structure.

### Styling the Web Interface

Modify the CSS in the `.erb` view files in the `views/` directory.

## Troubleshooting

### OpenAI API Errors

- **Authentication Error**: Check your API key is set correctly
- **Rate Limit Error**: Increase the `delay` parameter between requests
- **Token Limit**: Reduce `word_count` or use a model with larger context

### Database Issues

- If `blog.db` gets corrupted, delete it and rerun the generator
- Ensure SQLite is properly installed on your system

### Ruby/Sinatra Issues

- Make sure all gems are installed: `bundle install`
- Check Ruby version: `ruby --version` (should be 3.2.0+)
- If port 4567 is in use, edit `app.rb` to change the port

## Sample Output

After running the generator, you'll have:
- `blog.db` - SQLite database with all articles
- Articles accessible via web interface at `/blog`
- JSON API available at `/api/posts`

## Cost Estimation

Using `gpt-4o-mini`:
- ~700 words per article
- ~1400 tokens per article
- ~$0.015 per article (as of 2024)
- 10 articles ≈ $0.15

## What's Implemented

✅ OpenAI GPT integration for article generation  
✅ SQLite database storage  
✅ Sinatra web application  
✅ Markdown rendering with syntax highlighting  
✅ Blog listing and individual post pages  
✅ JSON API endpoints  
✅ Responsive, modern UI  
✅ Slug generation for URLs  

## Future Improvements

- [ ] Admin interface for managing articles
- [ ] Article editing and updating
- [ ] Search functionality
- [ ] Categories and tags
- [ ] RSS feed generation
- [ ] Article images generation (DALL-E integration)
- [ ] SEO optimization
- [ ] Comments system
- [ ] Article scheduling
- [ ] Multiple AI provider support (Anthropic, Google, etc.)

## License

This project is for educational purposes. Make sure to comply with OpenAI's usage policies.
