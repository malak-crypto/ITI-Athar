# Chat Completion API: Token and Cost Analysis

This simple Python script asks for a user message, sends it to the OpenAI Chat
Completions API, and prints the assistant reply, token usage, and estimated cost.
It gives the model a system role (`You are a helpful teaching assistant.`) and sends the
typed message as a user role.

The model defaults to `gpt-6-luna`. Check that this is the exact model name
available to your API account. Enter the current input and output prices in
`.env` as USD per 1 million tokens. The cost estimate uses those two prices.

## Setup on Windows

Open PowerShell in the `Week3` folder and install the dependencies:

```powershell
python -m pip install -r requirements.txt
```

Edit the provided `.env` file and replace the placeholders:

```dotenv
OPENAI_API_KEY=your_api_key
OPENAI_MODEL=gpt-6-luna
INPUT_USD_PER_1M_TOKENS=your_input_price
OUTPUT_USD_PER_1M_TOKENS=your_output_price
```

If needed, recreate `.env` from `.env.example`:

```powershell
Copy-Item .env.example .env
```

Keep your API key private. `.env` is excluded from Git.

## Run

```powershell
python main.py
```

Type a message when prompted. The script sends it with the assistant role
instructions, then prints token counts and the estimated cost.