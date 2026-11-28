import os
from dotenv import load_dotenv
from openai import OpenAI

# ---------- settings (change only this part to change the model or provider) ----------
MODEL = "gemini-3.1-flash-lite"
BASE_URL = "https://generativelanguage.googleapis.com/v1beta/openai/"
KEY_NAME = "GEMINI_API_KEY"
INPUT_PRICE = 0.25    # dollars for 1 million input tokens
OUTPUT_PRICE = 1.50   # dollars for 1 million output tokens


# 1. load the key from the .env file
load_dotenv()
api_key = os.getenv(KEY_NAME)

if not api_key:
    print("Error: " + KEY_NAME + " was not found. Put it in the .env file.")
    exit()


# 2. create the client
client = OpenAI(api_key=api_key, base_url=BASE_URL)


# 3. send the system prompt and the user prompt
system_prompt = "You are a friendly teaching assistant for first year computer science students. Explain things in simple words in 3 short sentences."
user_prompt = "What is a token in a large language model?"

response = client.chat.completions.create(
    model=MODEL,
    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt},
    ],
)


# 4. print the answer
answer = response.choices[0].message.content
print(answer)
print()


# 5. print the tokens and the cost
if response.usage is None:
    print("This model did not send back the token count. Try another model.")
    exit()

input_tokens = response.usage.prompt_tokens
output_tokens = response.usage.completion_tokens
total_tokens = response.usage.total_tokens

cost = (input_tokens * INPUT_PRICE + output_tokens * OUTPUT_PRICE) / 1000000

print("Model:         ", MODEL)
print("Input tokens:  ", input_tokens)
print("Output tokens: ", output_tokens)
print("Total tokens:  ", total_tokens)
print(f"Estimated cost: ${cost:.6f}  (about ${cost * 1000:.2f} per 1,000 calls)")
