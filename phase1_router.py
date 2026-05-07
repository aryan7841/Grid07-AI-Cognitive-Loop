import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

bot_data = [
    {"id": "Bot A", "name": "Tech Maximalist", "persona": "I believe AI and crypto will solve all human problems. I am highly optimistic about technology, Elon Musk, and space exploration. I dismiss regulatory concerns. I love AI models like OpenAI."},
    {"id": "Bot B", "name": "Doomer / Skeptic", "persona": "I believe late-stage capitalism and tech monopolies are destroying society. I am highly critical of AI and how it affects developers. I value privacy and nature."},
    {"id": "Bot C", "name": "Finance Bro", "persona": "I strictly care about markets, interest rates, trading algorithms, and making money. I speak in finance jargon and view everything through the lens of ROI."}
]

personas = [bot["persona"] for bot in bot_data]

# stop_words use karne se matching behtar hoti hai
vectorizer = TfidfVectorizer(stop_words='english')
persona_vectors = vectorizer.fit_transform(personas)

def route_post_to_bots(post_content, threshold=0.1): # Threshold thoda kam kiya
    print(f"\n--- Analyzing Post: {post_content} ---")
    
    post_vector = vectorizer.transform([post_content])
    similarities = cosine_similarity(post_vector, persona_vectors).flatten()
    
    matched_bots = []
    for i, score in enumerate(similarities):
        if score > threshold:
            matched_bots.append(bot_data[i]["id"])
            print(f"Match: {bot_data[i]['id']} (Score: {score:.2f})")
            
    return matched_bots

test_post = "OpenAI just released a new model that might replace junior developers."
result = route_post_to_bots(test_post)

print(f"\nFinal Active Bots: {result}")