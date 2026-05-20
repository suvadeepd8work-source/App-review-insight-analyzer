import json
import os
from datetime import datetime
from groq import Groq
from dotenv import load_dotenv
from quote_selector import select_quote

# Load environment variables
env_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), '.env')
load_dotenv(env_path)

INPUT_FILE = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'Phase_3_Theme_Engine', 'data', 'themed_reviews.json')
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), 'output')
OUTPUT_FILE = os.path.join(OUTPUT_DIR, 'weekly_pulse.md')

def generate_action_ideas(top_themes_with_quotes):
    client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
    
    prompt_data = ""
    for t in top_themes_with_quotes:
        prompt_data += f"- Theme: {t['title']}\n  Description: {t['description']}\n  Sample Quote: \"{t['quote']}\"\n\n"
        
    prompt = f"""
You are an expert product manager for GROWW.
Based on these user complaints/themes, suggest 3 actionable ideas for the product/growth team.

Themes and Quotes:
{prompt_data}

Return ONLY the 3 action ideas in markdown bullet points. Do not include introductory text.
"""
    print("Generating action ideas using Groq...")
    response = client.chat.completions.create(
        messages=[
            {"role": "system", "content": "You are a precise and insightful product manager."},
            {"role": "user", "content": prompt}
        ],
        model="llama-3.3-70b-versatile",
        temperature=0.7
    )
    return response.choices[0].message.content.strip()

def run_phase4():
    print("Starting Phase 4: Note Generator...")
    
    if not os.path.exists(INPUT_FILE):
        print(f"Error: Input file {INPUT_FILE} not found.")
        return
        
    with open(INPUT_FILE, 'r', encoding='utf-8') as f:
        data = json.load(f)
        
    themes = data.get('themes', [])
    if not themes:
        print("No themes found.")
        return
        
    # Rank themes by review_count descending
    themes.sort(key=lambda x: x.get('review_count', 0), reverse=True)
    
    # Select top 3
    top_3_themes = themes[:3]
    
    # Extract quotes and prepare data
    top_themes_with_quotes = []
    total_reviews = sum(t.get('review_count', 0) for t in themes)
    
    for theme in top_3_themes:
        quote = select_quote(theme.get('reviews', []))
        top_themes_with_quotes.append({
            'title': theme['title'],
            'description': theme['description'],
            'review_count': theme['review_count'],
            'avg_rating': theme['avg_rating'],
            'quote': quote
        })
        
    # Generate Action Ideas
    action_ideas_md = generate_action_ideas(top_themes_with_quotes)
    
    # Build Markdown Note
    today_str = datetime.now().strftime("%Y-%m-%d")
    
    md_content = f"# 🚀 GROWW Weekly Pulse\n\n"
    md_content += f"**Date:** {today_str}\n"
    md_content += f"**Total Reviews Processed:** {total_reviews}\n\n"
    
    md_content += "## 🏆 Top 3 Themes\n\n"
    for idx, t in enumerate(top_themes_with_quotes, 1):
        md_content += f"### {idx}. {t['title']} ({t['review_count']} reviews | {t['avg_rating']} ⭐ avg)\n"
        md_content += f"**Description:** {t['description']}\n\n"
        md_content += f"> \"{t['quote']}\"\n\n"
        
    md_content += "## 💡 Action Ideas for Product/Growth\n\n"
    md_content += action_ideas_md + "\n"
    
    # Save output
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
        f.write(md_content)
        
    print(f"Weekly pulse successfully generated at {OUTPUT_FILE}")

if __name__ == "__main__":
    run_phase4()
