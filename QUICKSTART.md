# 🚀 Quick Start Guide

## 1️⃣ Install Dependencies

```bash
pip install -r requirements_ai_models.txt
```

## 2️⃣ Configure API Keys (Choose One)

### Option A: Interactive Setup (Easiest - Just Paste Keys!)
```bash
python setup_ai_models.py
```
**This will:**
- Ask for each API key
- You just paste them in
- Automatically saves to `.env`
- Tests all connections

### Option B: Manual `.env` File
Create `.env` in the project root:
```env
OPENAI_API_KEY=sk-your-key-here
ANTHROPIC_API_KEY=sk-ant-your-key-here
DEEPGRAM_API_KEY=your-key-here
ELEVENLABS_API_KEY=your-key-here
```

## 3️⃣ Verify Configuration

```bash
python config_manager.py status
```

Should show ✅ for services you configured.

## 4️⃣ Test All Connections

```bash
python ai_connector.py test
```

## 5️⃣ Use in Your Code

```python
from ai_connector import AIModelFactory

# Create connector (API key comes from .env automatically!)
openai = AIModelFactory.create_connector("openai")

# Test connection
if openai.test_connection():
    # Use it
    response = openai.create_completion("Hello, AI!")
    print(response)
```

## Available AI Services

```python
# OpenAI (GPT-4, GPT-4o)
openai = AIModelFactory.create_connector("openai")

# Anthropic (Claude)
claude = AIModelFactory.create_connector("anthropic")

# Deepgram (Speech-to-Text)
deepgram = AIModelFactory.create_connector("deepgram")

# ElevenLabs (Text-to-Speech)
elevenlabs = AIModelFactory.create_connector("elevenlabs")
```

## Common Tasks

### Chat with GPT-4o
```python
from ai_connector import AIModelFactory
gpt = AIModelFactory.create_connector("openai")
response = gpt.create_completion("What is AI?", model="gpt-4o-mini")
print(response)
```

### Chat with Claude
```python
from ai_connector import AIModelFactory
claude = AIModelFactory.create_connector("anthropic")
response = claude.create_completion("Explain quantum computing")
print(response)
```

### Get list of available models
```python
from ai_connector import AIModelFactory
openai = AIModelFactory.create_connector("openai")
models = openai.get_models()
print(models)
```

## Using with Pipecat Bot

```python
from pipecat_ai_bot import PipecatAIBot

# Initialize
bot = PipecatAIBot()
bot.initialize_models()

# Process conversation
response = bot.process_user_message("Hello!", model="openai")
print(response)

# Convert to speech
audio = bot.convert_text_to_speech("Hello from AI!")
```

## Where to Get API Keys

| Service | Sign Up | Free Tier |
|---------|---------|-----------|
| **OpenAI** | https://platform.openai.com | $5 credit |
| **Anthropic** | https://console.anthropic.com | Trial available |
| **Deepgram** | https://console.deepgram.com | 30K requests/month |
| **ElevenLabs** | https://elevenlabs.io | $0.07/char free |

## Troubleshooting

**Q: "API key is required"**
- Did you run `python setup_ai_models.py`?
- Did you add keys to `.env`?

**Q: "openai module not found"**
- Run: `pip install -r requirements_ai_models.txt`

**Q: "Connection test fails"**
- Check your internet
- Verify API key is correct
- Check service status page

## Next Steps

1. ✅ Configure API keys (run `python setup_ai_models.py`)
2. ✅ Test connections (run `python ai_connector.py test`)
3. ✅ Start using in your code (import and go!)
4. 📖 Read [AI_MODELS_SETUP.md](AI_MODELS_SETUP.md) for advanced usage

---

**All set!** Start building with AI 🚀
