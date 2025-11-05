"""
AI Blog Article Generator
Generates blog articles using OpenAI's GPT API and saves them to a database.
"""

import os
import requests
import json
import sqlite3
from datetime import datetime
import time

class BlogGenerator:
    def __init__(self, api_key, model="gpt-4o-mini"):
        self.api_key = api_key
        self.model = model
        self.api_url = "https://api.openai.com/v1/chat/completions"
        self.db_path = "blog.db"
        self.init_database()
    
    def init_database(self):
        """Initialize SQLite database for storing articles."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS posts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                content TEXT NOT NULL,
                slug TEXT UNIQUE,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        conn.commit()
        conn.close()
        print(f"Database initialized: {self.db_path}")
    
    def generate_article(self, title, word_count=700, style="technical"):
        """Generate a single article using OpenAI API."""
        prompt = f"""Write a comprehensive {word_count}-word {style} article about "{title}".

Requirements:
- Include code examples where relevant
- Use proper headings and subheadings
- Write in Markdown format
- Make it engaging and informative
- Include practical examples
- Add a conclusion paragraph

Title: {title}
"""
        
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        payload = {
            "model": self.model,
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "temperature": 0.7,
            "max_tokens": word_count * 2  # Rough estimate: ~2 tokens per word
        }
        
        try:
            response = requests.post(self.api_url, headers=headers, json=payload, timeout=60)
            response.raise_for_status()
            
            result = response.json()
            content = result['choices'][0]['message']['content']
            return content.strip()
            
        except requests.exceptions.RequestException as e:
            print(f"Error generating article for '{title}': {e}")
            return None
    
    def create_slug(self, title):
        """Create a URL-friendly slug from title."""
        slug = title.lower()
        slug = slug.replace(' ', '-')
        slug = ''.join(c for c in slug if c.isalnum() or c == '-')
        slug = '-'.join(slug.split('-'))  # Remove multiple dashes
        return slug[:100]  # Limit length
    
    def save_article(self, title, content):
        """Save article to database."""
        slug = self.create_slug(title)
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Check if slug exists, if so add timestamp
        cursor.execute("SELECT COUNT(*) FROM posts WHERE slug = ?", (slug,))
        if cursor.fetchone()[0] > 0:
            slug = f"{slug}-{int(time.time())}"
        
        try:
            cursor.execute('''
                INSERT INTO posts (title, content, slug, created_at, updated_at)
                VALUES (?, ?, ?, ?, ?)
            ''', (title, content, slug, datetime.now(), datetime.now()))
            conn.commit()
            post_id = cursor.lastrowid
            print(f"✓ Saved article: '{title}' (ID: {post_id}, Slug: {slug})")
            return post_id
        except sqlite3.IntegrityError:
            print(f"✗ Failed to save article (duplicate slug): {slug}")
            return None
        finally:
            conn.close()
    
    def generate_from_titles(self, titles, word_count=700, style="technical", delay=2):
        """Generate multiple articles from a list of titles."""
        print(f"\n{'='*60}")
        print(f"Generating {len(titles)} articles...")
        print(f"{'='*60}\n")
        
        results = []
        for i, title in enumerate(titles, 1):
            print(f"[{i}/{len(titles)}] Generating: '{title}'...")
            
            content = self.generate_article(title, word_count, style)
            
            if content:
                post_id = self.save_article(title, content)
                results.append({
                    'title': title,
                    'post_id': post_id,
                    'success': post_id is not None
                })
            else:
                results.append({
                    'title': title,
                    'post_id': None,
                    'success': False
                })
            
            # Rate limiting: wait between requests
            if i < len(titles):
                print(f"Waiting {delay} seconds before next request...\n")
                time.sleep(delay)
        
        # Summary
        print(f"\n{'='*60}")
        print("Generation Summary:")
        print(f"{'='*60}")
        successful = sum(1 for r in results if r['success'])
        print(f"Successful: {successful}/{len(titles)}")
        print(f"Failed: {len(titles) - successful}/{len(titles)}")
        print(f"\nAll articles saved to: {self.db_path}")
        
        return results
    
    def get_all_articles(self):
        """Retrieve all articles from database."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT id, title, slug, created_at FROM posts ORDER BY created_at DESC")
        articles = cursor.fetchall()
        conn.close()
        return articles


def main():
    """Main function to run the generator."""
    # Get API key from environment variable
    api_key = os.getenv('OPENAI_API_KEY')
    
    if not api_key:
        print("ERROR: OPENAI_API_KEY environment variable not set!")
        print("Please set it using:")
        print("  export OPENAI_API_KEY='your-api-key-here'")
        print("\nOr on Windows:")
        print("  set OPENAI_API_KEY=your-api-key-here")
        return
    
    # Sample titles - replace with your own
    titles = [
        "Introduction to Machine Learning",
        "Building RESTful APIs with Python",
        "Understanding React Hooks",
        "Getting Started with Docker",
        "Web Scraping Best Practices",
        "Database Design Principles",
        "Introduction to GraphQL",
        "Modern JavaScript ES6+ Features",
        "CI/CD Pipeline Setup",
        "Security Best Practices for Web Applications"
    ]
    
    # Initialize generator
    generator = BlogGenerator(api_key, model="gpt-4o-mini")
    
    # Generate articles
    generator.generate_from_titles(
        titles=titles,
        word_count=700,
        style="technical",
        delay=2  # 2 seconds between requests
    )
    
    # Display all articles
    print(f"\n{'='*60}")
    print("All Generated Articles:")
    print(f"{'='*60}")
    articles = generator.get_all_articles()
    for article in articles:
        print(f"ID: {article[0]} | {article[1]} | Slug: {article[2]}")


if __name__ == "__main__":
    main()
