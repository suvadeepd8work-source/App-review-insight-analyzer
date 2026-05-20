def select_quote(theme_reviews):
    """
    Selects a representative quote from a list of reviews.
    Prefers quotes of medium length (50-200 characters) that are articulate.
    """
    best_quote = None
    for r in theme_reviews:
        text = r.get('text', '')
        if 50 <= len(text) <= 200:
            best_quote = text
            break
            
    if not best_quote and theme_reviews:
        best_quote = theme_reviews[0].get('text', '')
        
    return best_quote
