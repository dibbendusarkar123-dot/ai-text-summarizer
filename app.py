import os
import openai

# Safely gets the secure environment key without exposing secrets
openai.api_key = os.environ.get("OPENAI_API_KEY")

def summarize_text(long_text):
    print("Sending text to AI model...")
    
    # This sends the user's text to ChatGPT to distill it down
    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "You are a professional assistant. Summarize the text in 3 bullet points."},
            {"role": "user", "content": long_text}
        ]
    )
    return response.choices.message['content']
