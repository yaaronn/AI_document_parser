import base64
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)

def encode_image(path):
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode()

def extract_matches(image_path):

    with open("schema.json") as f:
        schema = f.read()

    with open("prompt.txt") as f:
        prompt = f.read().replace("{schema}", schema)

    image_b64 = encode_image(image_path)

    response = client.chat.completions.create(
        model="openai/gpt-4o-mini",
        temperature=0,
        messages=[
            {"role": "system", "content": prompt},
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": "Extract all match rows"},
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:image/jpeg;base64,{image_b64}"
                        }
                    }
                ]
            }
        ]
    )

    text = response.choices[0].message.content

    # remove accidental markdown wrapping
    text = text.replace("```json", "").replace("```", "").strip()

    return text

