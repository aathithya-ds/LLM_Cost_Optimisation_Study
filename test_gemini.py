
import os
from dotenv import load_dotenv
from google import genai

# Load API key from .env
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("API KEY NOT FOUND!")
else:
    try:
        client = genai.Client(api_key=api_key)

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents="Explain Artificial Intelligence in 3 simple sentences."
        )

        print("\nGEMINI API CONNECTED SUCCESSFULLY!")
        print("\nAI RESPONSE:")
        print(response.text)

        print("\nTOKEN USAGE:")
        print(response.usage_metadata)

    except Exception as e:
        print("ERROR:", e)
