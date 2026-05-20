import json
from groq import Groq
import os
from dotenv import load_dotenv

env_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), '.env')
load_dotenv(env_path)

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

CLASSIFICATION_PROMPT = """
You are classifying GROWW Play Store reviews into predefined themes.

Themes:
{themes_json}

Classify each review below into exactly ONE theme. Return ONLY a valid JSON array 
with review_id and assigned theme_id. Do not include any other text.

Reviews:
{batch_reviews}

Return format:
[
  {{"review_id": "...", "theme_id": 1}},
  ...
]
"""

def group_reviews(reviews, themes, batch_size=50):
    print(f"Grouping {len(reviews)} reviews into themes using Groq in batches of {batch_size}...")
    
    themes_json = json.dumps(themes, indent=2)
    all_classifications = []
    
    for i in range(0, len(reviews), batch_size):
        batch = reviews[i:i+batch_size]
        print(f"Processing batch {i//batch_size + 1}/{(len(reviews)-1)//batch_size + 1} ({len(batch)} reviews)...")
        
        # Format reviews for prompt
        batch_reviews = "\n".join([f"ID: {r['review_id']} | Text: {r['text']}" for r in batch])
        
        prompt = CLASSIFICATION_PROMPT.format(themes_json=themes_json, batch_reviews=batch_reviews)
        
        response = client.chat.completions.create(
            messages=[
                {"role": "system", "content": "You are a precise data classification system. Always output strictly valid JSON. Return nothing but the JSON array."},
                {"role": "user", "content": prompt}
            ],
            model="llama-3.3-70b-versatile",
            temperature=0.0
        )
        
        content = response.choices[0].message.content
        
        if content.strip().startswith("```json"):
            content = content.replace("```json", "", 1)
            if content.strip().endswith("```"):
                content = content[:content.rfind("```")]
            
        try:
            classifications = json.loads(content.strip())
            all_classifications.extend(classifications)
        except json.JSONDecodeError as e:
            print("Error decoding JSON from Groq for batch:", content)
            raise e
            
    return all_classifications
