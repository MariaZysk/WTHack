# 🎯 AI Models Connection System - Overview

A complete, production-ready system for connecting to AI models with minimal setup. Just paste your API keys and you're ready to go!

## 📋 What You Get

### Core Files

1. **`config_manager.py`** - Configuration management
   - Set/get API keys
   - Validate configuration
   - Interactive setup wizard

2. **`ai_connector.py`** - Unified AI model interface
   - `OpenAIConnector` - Chat & text
   - `AnthropicConnector` - Claude models
   - `DeepgramConnector` - Speech-to-Text
   - `ElevenLabsConnector` - Text-to-Speech
   - `AIModelFactory` - Easy connector creation

3. **`pipecat_ai_bot.py`** - High-level bot interface
   - `PipecatAIBot` class
   - Ready for Pipecat integration
   - Simple method calls for common tasks

4. **`setup_ai_models.py`** - Interactive setup
   - Wizard for configuring API keys
   - Connection testing
   - Status display

### Documentation

- **`QUICKSTART.md`** - Get started in 5 minutes
- **`AI_MODELS_SETUP.md`** - Detailed setup guide
- **`requirements_ai_models.txt`** - All dependencies
- **`.gitignore`** - Protect your API keys

## 🚀 How It Works

### 1. Setup (5 minutes, one-time)

```bash
# Install dependencies
pip install -r requirements_ai_models.txt

# Run interactive setup
python setup_ai_models.py

# Just paste your API keys when prompted!
```

### 2. Use in Code

```python
from ai_connector import AIModelFactory

# Create connector (API key from .env automatically)
openai = AIModelFactory.create_connector("openai")

# Test and use
if openai.test_connection():
    response = openai.create_completion("What is AI?")
    print(response)
```

### 3. Check Status Anytime

```bash
python config_manager.py status
python ai_connector.py test
```

## 🔑 Supported Services

| Service | Connector | Use Cases |
|---------|-----------|-----------|
| **OpenAI** | `AIModelFactory.create_connector("openai")` | Chat, text generation, GPT-4/4o |
| **Anthropic** | `AIModelFactory.create_connector("anthropic")` | Chat, text, Claude models |
| **Deepgram** | `AIModelFactory.create_connector("deepgram")` | Speech-to-text, transcription |
| **ElevenLabs** | `AIModelFactory.create_connector("elevenlabs")` | Text-to-speech, voice synthesis |

## 💡 Usage Patterns

### Pattern 1: Simple Completion
```python
from ai_connector import AIModelFactory

openai = AIModelFactory.create_connector("openai")
response = openai.create_completion("Your prompt here")
```

### Pattern 2: Specific Model
```python
claude = AIModelFactory.create_connector("anthropic")
response = claude.create_completion(
    "Your prompt",
    model="claude-3-5-sonnet-20241022"
)
```

### Pattern 3: High-Level Bot
```python
from pipecat_ai_bot import PipecatAIBot

bot = PipecatAIBot()
bot.initialize_models()

# Use all models through bot
response = bot.process_user_message("Hello!")
audio = bot.convert_text_to_speech(response)
```

## 📁 File Structure

```
project/
├── config_manager.py           # Configuration system
├── ai_connector.py             # AI model interfaces
├── pipecat_ai_bot.py          # High-level bot class
├── setup_ai_models.py         # Interactive setup
│
├── AI_MODELS_SETUP.md         # Detailed guide
├── QUICKSTART.md              # Quick start (5 min)
├── requirements_ai_models.txt # Dependencies
├── .gitignore                 # Protect secrets
│
└── .env                       # Your API keys (auto-created)
    └── NEVER COMMIT THIS!
```

## 🔐 Security

✅ **What's Protected:**
- API keys stored locally in `.env` only
- `.gitignore` prevents accidental commits
- Keys shown partially in logs

🛑 **Never:**
- Share your `.env` file
- Commit `.env` to git
- Paste keys in public places

## 🎮 Interactive Setup

```
$ python setup_ai_models.py

╔══════════════════════════════════════════╗
║  🤖 AI Models Setup - Pipecat Meet Bot   ║
╚══════════════════════════════════════════╝

Step 1: Checking current configuration...

📊 Configuration Status
════════════════════════════════════════════
❌ OPENAI            Not configured
❌ ANTHROPIC         Not configured
❌ DEEPGRAM          Not configured
❌ ELEVENLABS        Not configured
════════════════════════════════════════════

Would you like to configure API keys? (y/n): y

════════════════════════════════════════════
🤖 AI Models Configuration Wizard
════════════════════════════════════════════

📝 Configure OpenAI (GPT-4, GPT-4o, etc.)
   (Leave empty to skip)
   Enter OPENAI API key: sk-proj-...
✅ API key set for OPENAI

... [repeat for other services] ...

✨ Configuration complete!
📁 Saved to: .env
════════════════════════════════════════════

Step 2: Testing connections...

🧪 Testing AI Model Connections
════════════════════════════════════════════
✅ OpenAI connection successful
...
════════════════════════════════════════════
```

## 🧪 Testing

```bash
# Test all connections
python ai_connector.py test

# Check configuration
python config_manager.py status

# Run with verbose output
VERBOSE=1 python setup_ai_models.py
```

## 📦 Example: Complete Pipeline

```python
from pipecat_ai_bot import PipecatAIBot

# 1. Create bot (loads API keys from .env)
bot = PipecatAIBot()
bot.initialize_models()

# 2. Get user input
user_message = "Tell me a joke about programming"

# 3. Process with LLM
response = bot.process_user_message(user_message, model="openai")
print(f"AI: {response}")

# 4. Convert to speech
audio = bot.convert_text_to_speech(response, voice="Bella")

# 5. Done! (now send audio to meeting)
```

## 🔧 For Developers

### Extend with New Service

```python
from ai_connector import AIModelConnector

class MyServiceConnector(AIModelConnector):
    def __init__(self, api_key=None):
        api_key = api_key or os.getenv("MYSERVICE_API_KEY")
        super().__init__(api_key)
        # Initialize your client
    
    def test_connection(self) -> bool:
        # Implement connection test
        pass
    
    def get_models(self) -> list:
        # Return available models
        pass
```

### Add to Factory

```python
class AIModelFactory:
    @staticmethod
    def create_connector(service: str, api_key=None):
        connectors = {
            # ... existing ...
            "myservice": MyServiceConnector,
        }
        # ... rest of code ...
```

## 📚 Command Reference

```bash
# Setup
python setup_ai_models.py                    # Interactive setup
pip install -r requirements_ai_models.txt   # Install deps

# Status & Testing
python config_manager.py status              # Show config
python config_manager.py setup               # Run wizard again
python ai_connector.py test                  # Test connections

# Usage
python pipecat_ai_bot.py                    # Example usage
```

## ⚡ Quick Wins

- ✅ 5-minute setup with copy/paste
- ✅ Works with all major AI providers
- ✅ Automatic API key management
- ✅ Built-in connection testing
- ✅ Production-ready error handling
- ✅ Easy Pipecat integration

## 🎓 Learning Resources

1. **Start**: Read [QUICKSTART.md](QUICKSTART.md)
2. **Setup**: Run `python setup_ai_models.py`
3. **Learn**: Check examples in each module
4. **Reference**: See [AI_MODELS_SETUP.md](AI_MODELS_SETUP.md)
5. **Extend**: Modify `ai_connector.py` for custom needs

## 🚨 Common Issues & Solutions

| Issue | Solution |
|-------|----------|
| "API key is required" | Run `python setup_ai_models.py` |
| "Module not found" | Run `pip install -r requirements_ai_models.txt` |
| "Connection failed" | Check API key & internet, run `python ai_connector.py test` |
| ".env not found" | Run `python setup_ai_models.py` first |

## 📞 Support

- 📖 Read the docstrings: `python -c "import ai_connector; help(ai_connector)"`
- 🔍 Check `.env` for configured services
- ✅ Run tests: `python ai_connector.py test`
- 📝 Check log output for detailed errors

---

## 🎉 You're Ready!

```bash
# 1. Install
pip install -r requirements_ai_models.txt

# 2. Setup (just paste your API keys!)
python setup_ai_models.py

# 3. Start coding!
python -c "from ai_connector import AIModelFactory; print(AIModelFactory.create_connector('openai').get_models()[:3])"
```

**Next Step:** Read [QUICKSTART.md](QUICKSTART.md) for your first example! 🚀
