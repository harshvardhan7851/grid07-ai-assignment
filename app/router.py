import os
import time
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
from personas import PERSONAS
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get HF Token if available
hf_token = os.getenv("HF_TOKEN")

def get_model(model_name='all-MiniLM-L6-v2', retries=3, delay=5):
    """Load model with retries to handle network instability."""
    for i in range(retries):
        try:
            return SentenceTransformer(model_name, token=hf_token)
        except Exception as e:
            if i < retries - 1:
                print(f"Warning: Failed to load model '{model_name}' (Attempt {i+1}/{retries}). Error: {e}")
                print(f"Retrying in {delay} seconds...")
                time.sleep(delay)
            else:
                print(f"Error: Could not load model after {retries} attempts.")
                raise e

# Load embedding model
model = get_model()

# Store bot IDs
bot_ids = list(PERSONAS.keys())

# Convert persona text into embeddings
persona_texts = [
    PERSONAS[bot]["persona"]
    for bot in bot_ids
]

persona_vectors = model.encode(persona_texts)

# Create FAISS index
dimension = persona_vectors.shape[1]

index = faiss.IndexFlatIP(dimension)

# Normalize vectors
faiss.normalize_L2(persona_vectors)

# Add vectors to index
index.add(np.array(persona_vectors))


def route_post_to_bots(post_content, threshold=0.30):

    # Embed incoming post
    post_vector = model.encode([post_content])

    # Normalize
    faiss.normalize_L2(post_vector)

    # Search similarity
    scores, indices = index.search(post_vector, k=3)

    matched_bots = []

    print("\nSimilarity Scores:\n")

    for score, idx in zip(scores[0], indices[0]):

        print(f"{bot_ids[idx]} -> {score}")

        if score >= threshold:

            matched_bots.append({
                "bot_id": bot_ids[idx],
                "persona": PERSONAS[bot_ids[idx]]["name"],
                "similarity": float(score)
            })

    return matched_bots