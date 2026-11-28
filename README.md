# Week 3: Your First API Call

A Python script that sends a system prompt and a user prompt to the Gemini API (free tier, using the `openai` library), prints the answer, the token counts and the estimated cost.

## Files

| File | Description |
|---|---|
| `first_api_call.py` | The script |
| `output.txt` | Output of two runs (two models) and the cost comparison |
| `requirements.txt` | Libraries needed |
| `.env.example` | Example of the `.env` file |

## How to run

```
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Create a `.env` file:
```
GEMINI_API_KEY=paste-your-key-here
```

Run:
```
python first_api_call.py
```

## Result

| Model | Input tokens | Output tokens | Estimated cost |
|---|---|---|---|
| gemini-3.1-flash-lite | 36 | 63 | $0.000103 |
| gemini-3.5-flash-lite | 36 | 67 | $0.000178 |

Cost = (input tokens × input price + output tokens × output price) ÷ 1,000,000
