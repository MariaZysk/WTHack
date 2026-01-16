# 🚀 Quick Reference Card

## Your AI Stack

```
OpenAI GPT-4o-mini (LLM)
      ↓
Your App
      ↓
ElevenLabs Turbo v2.5 (TTS)
ElevenLabs Scribe v2 Realtime (STT)
```

## 2 API Keys Needed

| Service | API Key Variable | Get From |
|---------|------------------|----------|
| OpenAI | `OPENAI_API_KEY` | https://platform.openai.com/api-keys |
| ElevenLabs | `ELEVENLABS_API_KEY` | https://elevenlabs.io/account/api-keys |

## Setup (30 seconds)

```bash
pip install -r requirements_ai_models.txt
python setup_ai_models.py
```

## Code Examples

### Chat with GPT-4o-mini
```python
from ai_connector import AIModelFactory
openai = AIModelFactory.create_connector("openai")
response = openai.create_completion("Hello!")
print(response)
```

### Text-to-Speech
```python
elevenlabs = AIModelFactory.create_connector("elevenlabs")
audio = elevenlabs.text_to_speech("Hello world!")
```

### Speech-to-Text
```python
elevenlabs = AIModelFactory.create_connector("elevenlabs")
transcript = elevenlabs.transcribe_audio(audio_bytes)
```

### Complete Pipeline
```python
from pipecat_ai_bot import PipecatAIBot
bot = PipecatAIBot()
bot.initialize_models()
response = bot.process_user_message("What is AI?")
audio = bot.convert_text_to_speech(response)
```

## Commands

```bash
# Check setup
python config_manager.py status

# Test connections
python ai_connector.py test

# See example
python pipecat_ai_bot.py
```

## Available Voices

Bella, Noah, Elena, Liam, Charlotte, *(+ 10 more)*

## Models Used

- **LLM**: GPT-4o-mini
- **STT**: Scribe v2 Realtime
- **TTS**: Turbo v2.5

## Common Issues

| Issue | Fix |
|-------|-----|
| "API key required" | Run `python setup_ai_models.py` |
| "Module not found" | Run `pip install -r requirements_ai_models.txt` |
| "Connection failed" | Check API keys are correct |

## Documentation Files

| File | Purpose |
|------|---------|
| README.md | Overview |
| QUICKSTART.md | 5-min start |
| AI_MODELS_SETUP.md | Detailed guide |
| OPENAI_ELEVENLABS_SETUP.md | This setup |

---

**Ready?** → `python setup_ai_models.py` 🎉
