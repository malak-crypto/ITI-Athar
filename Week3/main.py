import os

from dotenv import load_dotenv
from openai import OpenAI, OpenAIError

load_dotenv()

if not os.getenv("OPENAI_API_KEY"):
    raise SystemExit("Add your OPENAI_API_KEY to the .env file.")

client = OpenAI()
model = os.getenv("OPENAI_MODEL", "gpt-6-luna")
system_message = "You are a helpful teaching assistant."
user_message = input("You: ")

if not user_message.strip():
    raise SystemExit("Please enter a message.")

try:
    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": system_message},
            {"role": "user", "content": user_message},
        ],
    )
except OpenAIError as error:
    raise SystemExit(f"OpenAI request failed: {error}") from error

print(f"\nAssistant: {response.choices[0].message.content}")

if response.usage:
    prompt_tokens = response.usage.prompt_tokens
    completion_tokens = response.usage.completion_tokens
    try:
        input_price = float(os.environ["INPUT_USD_PER_1M_TOKENS"])
        output_price = float(os.environ["OUTPUT_USD_PER_1M_TOKENS"])
    except (KeyError, ValueError):
        raise SystemExit(
            "Set valid input and output prices in the .env file."
        ) from None

    cost = (prompt_tokens * input_price + completion_tokens * output_price) / 1_000_000

    print(f"\nPrompt tokens: {prompt_tokens}")
    print(f"Completion tokens: {completion_tokens}")
    print(f"Total tokens: {response.usage.total_tokens}")
    print(f"Estimated cost: ${cost:.8f}")
else:
    print("\nToken usage was not included in the API response.")
