import json
from groq import Groq
import os
from dotenv import load_dotenv

env_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), '.env')
load_dotenv(env_path)

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

THEME_DISCOVERY_PROMPT = """
You are an expert product analyst for GROWW, a leading Indian investment app.

Below are recent Play Store reviews. Identify exactly 3 to 5 distinct 
themes that capture the major topics users are talking about.

Rules:
- Each theme must have a short title (3-5 words) and a one-line description
- Themes should be mutually exclusive and collectively exhaustive
- Focus on actionable product themes, not generic sentiments
- Return ONLY a valid JSON array, nothing else

Reviews:
{reviews_text}

Return format:
[
  {{"theme_id": 1, "title": "...", "description": "..."}},
  ...
]
"""

import random

def generate_themes(reviews):
    # Randomly sample at most 100 reviews to avoid hitting Groq's Token Per Minute (TPM) limit
    sample_size = min(len(reviews), 100)
    sampled_reviews = random.sample(reviews, sample_size)
    print(f"Generating themes using Groq with a sample of {sample_size} out of {len(reviews)} reviews...")
    
    # Format sampled reviews for prompt
    reviews_text = "\n".join([f"ID: {r['review_id']} | Rating: {r['rating']} | Text: {r['text']}" for r in sampled_reviews])
    
    prompt = THEME_DISCOVERY_PROMPT.format(reviews_text=reviews_text)

    
    response = client.chat.completions.create(
        messages=[
            {"role": "system", "content": "You are a precise data analyst. Always output strictly valid JSON."},
            {"role": "user", "content": prompt}
        ],
        model="llama-3.3-70b-versatile",
        temperature=0.2
    )
    
    content = response.choices[0].message.content
    
    # Sometimes LLMs wrap JSON in markdown blocks
    if content.strip().startswith("```json"):
        content = content.replace("```json", "", 1).replace("```", "", 1)
    
    try:
        themes = json.loads(content.strip())
        print(f"Discovered {len(themes)} themes.")
        return themes
    except json.JSONDecodeError as e:
        print("Error decoding JSON from Groq:", content)
        raise e
