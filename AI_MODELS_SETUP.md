# 🤖 AI Models Connection Setup

Simple, unified interface to connect to multiple AI models with just API keys.

## Quick Start (30 seconds)

```bash
python setup_ai_models.py
```

This will:
1. ✅ Check current configuration
2. 🔑 Prompt you to enter API keys (copy/paste only!)
3. 🧪 Test all connections
4. 📊 Show configuration status

## Supported AI Models

| Service | Purpose | Models |
|---------|---------|--------|
| **OpenAI** | LLM Chat & Text | GPT-4o-mini |
| **ElevenLabs** | Speech-to-Text & Text-to-Speech | Scribe v2 Realtime & Turbo v2.5 |

## Setup Methods

### Method 1: Interactive Setup (Recommended)

```bash
python setup_ai_models.py
```

### Method 2: Manual Configuration

Edit `.env` file and add your API keys:

```env
OPENAI_API_KEY=sk-...
ELEVENLABS_API_KEY=...
```

### Method 3: Set Individual Keys

```bash
python -c "from config_manager import ConfigManager; c = ConfigManager(); c.set_api_key('OPENAI', 'sk-...')"
```

## Verification

Check that everything is configured:

```bash
python config_manager.py status
```

Test all connections:

```bash
python ai_connector.py test
```

## Usage in Your Code

### Simple Usage

```python
from ai_connector import AIModelFactory

# Create connector
openai = AIModelFactory.create_connector("openai")

# Test connection
if openai.test_connection():
    # Use model
    response = openai.create_completion("Hello, how are you?")
    print(response)
```

### Speech-to-Text (ElevenLabs Scribe v2 Realtime)

```python
from ai_connector import AIModelFactory

elevenlabs = AIModelFactory.create_connector("elevenlabs")

if elevenlabs.test_connection():
    with open("audio.wav", "rb") as f:
        result = elevenlabs.transcribe_audio(f.read())
        print(result)
```

### Text-to-Speech (ElevenLabs Turbo v2.5)

```python
from ai_connector import AIModelFactory

elevenlabs = AIModelFactory.create_connector("elevenlabs")

if elevenlabs.test_connection():
    audio = elevenlabs.text_to_speech(
        "Hello, this is a test",
        voice="Bella"
    )
```

## Troubleshooting

### "API key is required"
- Make sure you ran `python setup_ai_models.py`
- Or manually added keys to `.env` file
- Run `python config_manager.py status` to verify

### "Package not installed"
- Install the required packages:
  ```bash
  pip install openai elevenlabs python-dotenv
  ```

### Connection test fails
- Verify your API keys are correct
- Check internet connection
- Some services may have rate limits - try again later

## File Structure

```
.
├── config_manager.py          # Configuration management
├── ai_connector.py            # AI model connectors
├── setup_ai_models.py         # Interactive setup
├── .env                       # Your API keys (auto-created)
└── README.md                  # This file
```

## Security Notes

- 🔒 `.env` file contains your API keys - **never commit to git**
- Add `.env` to `.gitignore`
- API keys are shown partially only (first 8 + last 4 chars)
- Keys are stored locally only

## What's Next?

Once configured, you can:

1. **Use in Pipecat projects** - Pass connectors to your pipeline
2. **Build chat applications** - Create interactive AI assistants
3. **Process audio** - Convert speech to text and back
4. **Batch operations** - Process multiple requests efficiently

## Example: Complete AI Pipeline

```python
from ai_connector import AIModelFactory

# Initialize
openai = AIModelFactory.create_connector("openai")
elevenlabs = AIModelFactory.create_connector("elevenlabs")

# 1. User input
user_message = "Tell me a joke"

# 2. LLM processing
response = openai.create_completion(user_message)
print(f"AI: {response}")

# 3. Convert to speech
audio = elevenlabs.text_to_speech(response, voice="Noah")

# Done!
```

## Commands Reference

| Command | Purpose |
|---------|---------|
| `python setup_ai_models.py` | Interactive setup wizard |
| `python config_manager.py status` | Check configuration status |
| `python config_manager.py setup` | Run setup wizard |
| `python ai_connector.py test` | Test all connections |

## Environment Variables

| Variable | Required | Purpose |
|----------|----------|---------|
| `OPENAI_API_KEY` | Yes | OpenAI GPT-4o-mini |
| `ELEVENLABS_API_KEY` | Yes | Speech-to-Text & Text-to-Speech |

## Support

- 📚 Read individual module docstrings: `python -c "import ai_connector; help(ai_connector.OpenAIConnector)"`
- 🔍 Check `.env` file for configured services
- ✅ Run tests: `python ai_connector.py test`

---

**Ready?** Run `python setup_ai_models.py` to get started! 🚀
