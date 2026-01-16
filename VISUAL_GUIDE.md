# 🎨 Visual Setup Guide

## Your AI Connection System - Complete!

```
┌─────────────────────────────────────────────────────────────┐
│         🤖 AI MODELS CONNECTION SYSTEM                       │
│                                                              │
│  Simple API Key Setup → Unified AI Interface → Your Code    │
└─────────────────────────────────────────────────────────────┘
```

## 📊 System Architecture

```
┌────────────────────────────────────────────────────────────────┐
│                    YOUR CODE                                    │
│  (Use AIModelFactory or PipecatAIBot directly)                 │
└────────────────────┬───────────────────────────────────────────┘
                     │
┌────────────────────▼───────────────────────────────────────────┐
│                 PIPECAT AI BOT                                  │
│  (pipecat_ai_bot.py) - High-level interface                    │
│  ├─ initialize_models()                                        │
│  ├─ process_user_message()                                     │
│  ├─ convert_text_to_speech()                                   │
│  └─ transcribe_audio()                                         │
└────────────────────┬───────────────────────────────────────────┘
                     │
┌────────────────────▼───────────────────────────────────────────┐
│              AI MODEL CONNECTORS                                │
│  (ai_connector.py) - Unified interface to all models           │
│                                                                │
│  ├─ OpenAIConnector         (GPT-4, GPT-4o)                   │
│  ├─ AnthropicConnector      (Claude)                          │
│  ├─ DeepgramConnector       (Speech-to-Text)                  │
│  └─ ElevenLabsConnector     (Text-to-Speech)                  │
└────────────────────┬───────────────────────────────────────────┘
                     │
┌────────────────────▼───────────────────────────────────────────┐
│           CONFIGURATION MANAGER                                 │
│  (config_manager.py) - Manages API keys                        │
│                                                                │
│  ├─ set_api_key()      → Store in .env                        │
│  ├─ get_api_key()      → Retrieve from .env                   │
│  └─ validate_api_key() → Check if configured                  │
└────────────────────┬───────────────────────────────────────────┘
                     │
┌────────────────────▼───────────────────────────────────────────┐
│                    .env FILE                                    │
│     (Your API Keys - Never commit!)                            │
│                                                                │
│  OPENAI_API_KEY=sk-...                                         │
│  ANTHROPIC_API_KEY=sk-ant-...                                 │
│  DEEPGRAM_API_KEY=...                                         │
│  ELEVENLABS_API_KEY=...                                       │
└────────────────────────────────────────────────────────────────┘
```

## 🚀 Quick Start Flow

```
START
  │
  ├─→ python setup_ai_models.py
  │   ├─→ Interactive wizard
  │   ├─→ Prompt for each API key (just paste!)
  │   └─→ Creates .env file
  │
  ├─→ python config_manager.py status
  │   └─→ Verify all keys configured ✓
  │
  ├─→ python ai_connector.py test
  │   └─→ Test all connections ✓
  │
  └─→ USE IN CODE
      ├─→ from ai_connector import AIModelFactory
      ├─→ connector = AIModelFactory.create_connector("openai")
      └─→ response = connector.create_completion("Hello")
         └─→ ✨ DONE!
```

## 📋 Setup Checklist

```
SETUP CHECKLIST
══════════════════════════════════════════════════════════════

□ 1. Install dependencies
     $ pip install -r requirements_ai_models.txt

□ 2. Run setup wizard
     $ python setup_ai_models.py
     (Just paste your API keys when prompted)

□ 3. Check configuration
     $ python config_manager.py status
     (Should show ✅ for each service)

□ 4. Test connections
     $ python ai_connector.py test
     (All should pass)

□ 5. Start using in code!
     from ai_connector import AIModelFactory
     openai = AIModelFactory.create_connector("openai")
     response = openai.create_completion("Your prompt")

══════════════════════════════════════════════════════════════
Total time: ~5 minutes
Difficulty: Just copy/paste API keys!
```

## 🎯 Use Cases

```
┌──────────────────────────────────────────────────────────────┐
│                    USE CASE 1                                 │
│              Simple Chat with GPT-4o                          │
├──────────────────────────────────────────────────────────────┤
│                                                               │
│  from ai_connector import AIModelFactory                      │
│  openai = AIModelFactory.create_connector("openai")           │
│  response = openai.create_completion("Hello!")               │
│  print(response)                                              │
│                                                               │
└──────────────────────────────────────────────────────────────┘

┌──────────────────────────────────────────────────────────────┐
│                    USE CASE 2                                 │
│              Chat with Claude                                 │
├──────────────────────────────────────────────────────────────┤
│                                                               │
│  from ai_connector import AIModelFactory                      │
│  claude = AIModelFactory.create_connector("anthropic")        │
│  response = claude.create_completion("Explain AI")            │
│  print(response)                                              │
│                                                               │
└──────────────────────────────────────────────────────────────┘

┌──────────────────────────────────────────────────────────────┐
│                    USE CASE 3                                 │
│              Audio Processing Pipeline                        │
├──────────────────────────────────────────────────────────────┤
│                                                               │
│  from pipecat_ai_bot import PipecatAIBot                      │
│  bot = PipecatAIBot()                                         │
│  bot.initialize_models()                                      │
│                                                               │
│  # Convert speech to text                                     │
│  transcript = bot.transcribe_audio(audio_data)                │
│  # Process with LLM                                           │
│  response = bot.process_user_message(transcript)              │
│  # Convert back to speech                                     │
│  audio_out = bot.convert_text_to_speech(response)             │
│                                                               │
└──────────────────────────────────────────────────────────────┘

┌──────────────────────────────────────────────────────────────┐
│                    USE CASE 4                                 │
│              Using Multiple Models                            │
├──────────────────────────────────────────────────────────────┤
│                                                               │
│  from ai_connector import AIModelFactory                      │
│  openai = AIModelFactory.create_connector("openai")           │
│  claude = AIModelFactory.create_connector("anthropic")        │
│  tts = AIModelFactory.create_connector("elevenlabs")          │
│                                                               │
│  # Use GPT-4o                                                │
│  gpt_response = openai.create_completion("Query")             │
│  # Use Claude                                                 │
│  claude_response = claude.create_completion("Query")          │
│  # Convert to speech                                          │
│  audio = tts.text_to_speech(gpt_response)                     │
│                                                               │
└──────────────────────────────────────────────────────────────┘
```

## 📁 Files You Have

```
d:\Projekty\WTHack\
│
├─ CORE SYSTEM (Ready to use!)
│  ├─ config_manager.py              Configuration system
│  ├─ ai_connector.py                AI model connectors
│  ├─ pipecat_ai_bot.py             High-level bot interface
│  └─ setup_ai_models.py            Interactive setup
│
├─ DOCUMENTATION (Read these!)
│  ├─ QUICKSTART.md                 5-minute guide ⭐ START HERE
│  ├─ AI_MODELS_SETUP.md            Detailed setup guide
│  ├─ SYSTEM_OVERVIEW.md            Complete documentation
│  └─ SYSTEM_SETUP_COMPLETE.md      Summary of what you have
│
├─ CONFIGURATION
│  ├─ requirements_ai_models.txt    All dependencies
│  ├─ .gitignore                    Protect your secrets
│  └─ .env                          (auto-created with keys)
│
└─ INTEGRATION
   └─ setup_ai_integration.sh        Connect with existing script
```

## 🎓 Learning Path

```
LEARNING PROGRESSION
═════════════════════════════════════════════════════════════

BEGINNER (Start here!)
  1. Read QUICKSTART.md (5 min)
  2. Run python setup_ai_models.py (5 min)
  3. Run python ai_connector.py test (1 min)
  → Now you're ready! ✨

INTERMEDIATE
  1. Read AI_MODELS_SETUP.md (15 min)
  2. Try examples from each service (10 min)
  3. Integrate into your code (varies)

ADVANCED
  1. Read source code docstrings
  2. Extend with custom connectors
  3. Optimize for your use case

═════════════════════════════════════════════════════════════
```

## 💡 Key Concepts

```
CONCEPT: API Keys
  What: Your credentials for AI services
  Where: Stored in .env file (never shared!)
  How: Get from service websites (OpenAI, Anthropic, etc.)

CONCEPT: Connectors
  What: Objects that connect to AI models
  Types: OpenAI, Anthropic, Deepgram, ElevenLabs
  Usage: connector = AIModelFactory.create_connector("openai")

CONCEPT: Configuration Manager
  What: Manages API keys and setup
  Purpose: Load keys from .env, validate setup
  Usage: config = ConfigManager()

CONCEPT: Factory Pattern
  What: Creates connectors easily
  Benefit: Don't need to know implementation details
  Usage: connector = AIModelFactory.create_connector("service_name")
```

## 🔄 Integration with Pipecat

```
EXISTING SCRIPT + NEW AI SYSTEM
═════════════════════════════════════════════════════════════

Your current Pipecat setup:
  pipecat_meet_bot_script.sh (existing)

Now add AI models:
  python setup_ai_models.py        (configure API keys)
  python pipecat_ai_bot.py         (use in your code)

Result:
  Complete AI pipeline ready for Meet bot!

═════════════════════════════════════════════════════════════
```

## 🚀 Next Steps

```
1️⃣  Install
    pip install -r requirements_ai_models.txt

2️⃣  Configure (COPY/PASTE ONLY!)
    python setup_ai_models.py
    └─ Prompts you for each API key
    └─ You paste it in
    └─ Done!

3️⃣  Verify
    python config_manager.py status
    python ai_connector.py test

4️⃣  Use in Code
    from ai_connector import AIModelFactory
    openai = AIModelFactory.create_connector("openai")
    response = openai.create_completion("Your prompt")

5️⃣  Celebrate! 🎉
    You now have AI models connected!
```

---

**Ready to begin?** Start with [QUICKSTART.md](QUICKSTART.md) 🚀
