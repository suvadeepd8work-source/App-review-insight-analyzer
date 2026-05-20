import json
import os
from datetime import datetime, timedelta, timezone
from pii_scrubber import scrub_pii

INPUT_FILE = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'Phase_1_Data_Acquisition', 'data', 'raw_reviews.json')
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), 'data')
OUTPUT_FILE = os.path.join(OUTPUT_DIR, 'cleaned_reviews.json')

WEEKS_WINDOW = 8

def process_reviews():
    print("Starting Phase 2: Data Processing & PII Scrubbing...")
    
    if not os.path.exists(INPUT_FILE):
        print(f"Error: Input file {INPUT_FILE} not found.")
        return

    with open(INPUT_FILE, 'r', encoding='utf-8') as f:
        raw_reviews = json.load(f)

    print(f"Loaded {len(raw_reviews)} raw reviews.")

    # Deduplication
    unique_reviews = {}
    for r in raw_reviews:
        unique_reviews[r['review_id']] = r
    
    deduped_list = list(unique_reviews.values())
    print(f"After deduplication: {len(deduped_list)} reviews.")

    # Date filtering
    cutoff_date = datetime.now(timezone.utc) - timedelta(weeks=WEEKS_WINDOW)
    cleaned_reviews = []

    for r in deduped_list:
        try:
            review_date = datetime.fromisoformat(r['date']).replace(tzinfo=timezone.utc)
            # Filter by 12 weeks window
            if review_date >= cutoff_date:
                # PII Scrubbing
                r['text'] = scrub_pii(r.get('text', ''))
                if r.get('reply_content'):
                    r['reply_content'] = scrub_pii(r['reply_content'])
                
                cleaned_reviews.append(r)
        except Exception as e:
            print(f"Error processing date for review {r.get('review_id')}: {e}")

    print(f"After date filtering ({WEEKS_WINDOW} weeks): {len(cleaned_reviews)} reviews.")

    # Save to output
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
        json.dump(cleaned_reviews, f, indent=4, ensure_ascii=False)

    print(f"Saved cleaned reviews to {OUTPUT_FILE}")

if __name__ == "__main__":
    process_reviews()
