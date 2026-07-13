from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import re
import random

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Payload(BaseModel):
    description: str

STOP_WORDS = {"the", "a", "and", "is", "in", "it", "you", "of", "to", "for", "with", "on", "this", "my", "that", "i", "me", "how"}
EMOJIS = ["🚀", "🔥", "💡", "✨", "💸", "📈", "💯", "👑", "🎬", "🙌"]

@app.post("/generate")
def generate_hashtags(payload: Payload):
    # 1. Clean up spacing and strip accidental line breaks
    cleaned_input = " ".join(payload.description.split())
    
    # 2. Extract keywords from the text using regex
    words = re.findall(r'\b\w+\b', cleaned_input.lower())
    extracted_tags = [f"#{w}" for w in words if w not in STOP_WORDS and len(w) > 2]
    
    # 3. Safely deduplicate tags
    unique_tags = list(dict.fromkeys(extracted_tags))
    
    # Fallback trending tags if description is too short
    viral_fillers = ["fyp", "trending", "viral", "foryoupage", "xyzbca"]
    while len(unique_tags) < 5:
        filler = f"#{random.choice(viral_fillers)}"
        if filler not in unique_tags:
            unique_tags.append(filler)
            
    # 4. Strictly limit to the 5 best hashtags
    best_five_tags = unique_tags[:5]
    
    # 5. Append a relevant finishing emoji to the caption phrase
    chosen_emoji = random.choice(EMOJIS)
    final_caption = f"{cleaned_input} {chosen_emoji}"
    
    # 6. Neatly stack them below it
    stacked_tags = "\n".join(best_five_tags)
    ready_to_post = f"{final_caption}\n\n{stacked_tags}"
    
    return {
        "hashtags": best_five_tags,
        "ready_to_post": ready_to_post
    }
