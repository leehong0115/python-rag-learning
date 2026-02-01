# OpenRouter Setup Guide

This guide will help you set up OpenRouter for your RAG system.

## Why OpenRouter?

- **Free models available** (like Llama, Gemini)
- **Access to multiple LLM providers** (OpenAI, Anthropic, Google, Meta, etc.)
- **Easy to switch between models** without changing code
- **Pay-per-use pricing** for premium models

## Step-by-Step Setup

### 1. Get Your OpenRouter API Key

1. Go to [openrouter.ai](https://openrouter.ai/)
2. Click "Sign In" (top right)
3. Sign in with Google, GitHub, or email
4. Once logged in, go to [Keys](https://openrouter.ai/keys)
5. Click "Create Key"
6. Give it a name (e.g., "RAG Learning")
7. Copy the API key (starts with `sk-or-...`)

### 2. Create Your .env File

In your project folder (`c:\Users\60111\Desktop\Study\rag\`), create a file named `.env`:

```env
LLM_API_KEY=sk-or-v1-xxxxxxxxxxxxxxxxxxxxx
LLM_BASE_URL=https://openrouter.ai/api/v1
LLM_MODEL=meta-llama/llama-3.1-8b-instruct:free
```

**Replace** `sk-or-v1-xxxxxxxxxxxxxxxxxxxxx` with your actual API key!

### 3. Choose a Model

#### Free Models (Great for Learning!)

```env
# Llama 3.1 8B - Fast, good for most tasks
LLM_MODEL=meta-llama/llama-3.1-8b-instruct:free

# Google Gemini Flash - Very fast, good quality
LLM_MODEL=google/gemini-2.0-flash-exp:free

# Llama 3.3 70B - Slower but higher quality
LLM_MODEL=meta-llama/llama-3.3-70b-instruct:free
```

#### Paid Models (If you want premium quality)

```env
# Claude 3.5 Sonnet - Excellent quality (~$3 per million tokens)
LLM_MODEL=anthropic/claude-3.5-sonnet

# GPT-4 Turbo - Very capable (~$10 per million tokens)
LLM_MODEL=openai/gpt-4-turbo

# GPT-3.5 Turbo - Fast and cheap (~$0.50 per million tokens)
LLM_MODEL=openai/gpt-3.5-turbo
```

See all models at: [openrouter.ai/models](https://openrouter.ai/models)

### 4. Test Your Setup

Run the RAG system:

```bash
python main.py
```

You should see:
```
✓ LLM configured: OpenRouter
  Model: meta-llama/llama-3.1-8b-instruct:free
```

If you see this, you're all set!

## Example .env File

Here's a complete example:

```env
# OpenRouter Configuration
LLM_API_KEY=sk-or-v1-1a2b3c4d5e6f7g8h9i0j1k2l3m4n5o6p7q8r9s0t1u2v3w4x5y6z
LLM_BASE_URL=https://openrouter.ai/api/v1
LLM_MODEL=meta-llama/llama-3.1-8b-instruct:free
```

## Troubleshooting

### "Warning: LLM_API_KEY not found"
- Make sure your `.env` file is in the project root folder
- Check that it's named exactly `.env` (not `.env.txt`)
- Make sure the API key starts with `sk-or-`

### "Error: Invalid API key"
- Double-check you copied the full API key
- Make sure there are no extra spaces in the `.env` file

### Want to check your usage?
- Go to [openrouter.ai/activity](https://openrouter.ai/activity)
- See how many tokens you've used and costs (free models show $0)

## Switching Models

To try a different model, just change the `LLM_MODEL` line in your `.env` file:

```env
# Before
LLM_MODEL=meta-llama/llama-3.1-8b-instruct:free

# After
LLM_MODEL=google/gemini-2.0-flash-exp:free
```

Then restart the program. That's it!

## Cost Management

Free models have rate limits but are great for learning. If you add credits to OpenRouter:
- Start with $5-10 to experiment
- Free models cost $0
- Paid models charge per token (input + output)
- Check pricing at [openrouter.ai/models](https://openrouter.ai/models)

## Next Steps

1. Create your `.env` file with OpenRouter credentials
2. Run `python main.py`
3. Ingest your offer letter
4. Ask questions!

Happy learning!
