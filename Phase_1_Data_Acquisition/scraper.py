import json
import os
import datetime
from google_play_scraper import Sort, reviews

from langdetect import detect, LangDetectException

APP_ID = 'com.nextbillion.groww'
MAX_REVIEWS = 1000
OUTPUT_FILE = os.path.join(os.path.dirname(__file__), 'data', 'raw_reviews.json')

def scrape_reviews():
    print(f"Scraping up to {MAX_REVIEWS} reviews for {APP_ID}...")
    
    # Fetch reviews
    result, continuation_token = reviews(
        APP_ID,
        lang='en', 
        country='in', 
        sort=Sort.NEWEST, 
        count=MAX_REVIEWS
    )
    
    cleaned_reviews = []
    
    for r in result:
        content = r.get("content")
        # Filter: Skip reviews with less than 5 words
        if not content or len(content.split()) < 5:
            continue
            
        # Filter: Skip reviews not in English
        try:
            if detect(content) != 'en':
                continue
        except LangDetectException:
            continue # Skip if language cannot be detected
            
        # PII mitigation: explicitly exclude userName and userImage
        cleaned_review = {
            "review_id": r.get("reviewId"),
            "rating": r.get("score"),
            "text": content,
            "date": r.get("at").isoformat() if r.get("at") else None,
            "thumbs_up_count": r.get("thumbsUpCount"),
            "reply_content": r.get("replyContent"),
            "reply_date": r.get("repliedAt").isoformat() if r.get("repliedAt") else None
        }
        cleaned_reviews.append(cleaned_review)
        
    print(f"Fetched {len(cleaned_reviews)} reviews.")
    
    # Ensure data directory exists
    os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)
    
    # Save to JSON
    with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
        json.dump(cleaned_reviews, f, indent=4, ensure_ascii=False)
        
    print(f"Saved reviews to {OUTPUT_FILE}")

if __name__ == "__main__":
    scrape_reviews()
