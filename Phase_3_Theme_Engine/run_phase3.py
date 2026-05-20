import json
import os
from datetime import datetime, timezone
from theme_generator import generate_themes
from review_grouper import group_reviews

INPUT_FILE = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'Phase_2_Data_Processing', 'data', 'cleaned_reviews.json')
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), 'data')
OUTPUT_FILE = os.path.join(OUTPUT_DIR, 'themed_reviews.json')

def run_phase3():
    print("Starting Phase 3: Theme Engine...")
    
    if not os.path.exists(INPUT_FILE):
        print(f"Error: Input file {INPUT_FILE} not found.")
        return
        
    with open(INPUT_FILE, 'r', encoding='utf-8') as f:
        reviews = json.load(f)
        
    print(f"Loaded {len(reviews)} cleaned reviews.")
    
    if len(reviews) == 0:
        print("No reviews to process.")
        return
    
    # 1. Discover Themes
    themes = generate_themes(reviews)
    
    # 2. Group Reviews
    # For a small number of reviews (e.g. 52), we can do it in one batch. For larger, we'd need pagination.
    classifications = group_reviews(reviews, themes)
    
    # Create lookup map
    theme_map = {t['theme_id']: t for t in themes}
    for t in theme_map.values():
        t['reviews'] = []
        t['review_count'] = 0
        t['avg_rating'] = 0.0
        
    unclassified = []
    
    # Map classifications back to full review objects
    for review in reviews:
        assigned_theme_id = None
        for c in classifications:
            if c['review_id'] == review['review_id']:
                assigned_theme_id = c['theme_id']
                break
                
        if assigned_theme_id is not None and assigned_theme_id in theme_map:
            theme_map[assigned_theme_id]['reviews'].append(review)
        else:
            unclassified.append(review)
            
    # Calculate stats
    for t in theme_map.values():
        t['review_count'] = len(t['reviews'])
        if t['review_count'] > 0:
            avg = sum(r['rating'] for r in t['reviews']) / t['review_count']
            t['avg_rating'] = round(avg, 1)
            
    # Prepare final output
    output_data = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "themes": list(theme_map.values()),
        "unclassified_count": len(unclassified)
    }
    
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
        json.dump(output_data, f, indent=4, ensure_ascii=False)
        
    print(f"Successfully processed and grouped reviews into {len(themes)} themes.")
    print(f"Unclassified reviews: {len(unclassified)}")
    print(f"Saved themed reviews to {OUTPUT_FILE}")

if __name__ == "__main__":
    run_phase3()
