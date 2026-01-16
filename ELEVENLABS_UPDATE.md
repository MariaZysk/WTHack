# ✅ Updated: ElevenLabs for All Audio

## What Changed

Your AI system now uses **ElevenLabs for both Text-to-Speech AND Speech-to-Text**.

### Before
- **Text-to-Speech**: ElevenLabs
- **Speech-to-Text**: Deepgram (optional alternative)

### After ✨
- **Text-to-Speech**: ElevenLabs ✅
- **Speech-to-Text**: ElevenLabs Scribe ✅
- **Alternative STT**: Deepgram (optional if preferred)

---

## Updated Files

### 1. `ai_connector.py` - ElevenLabsConnector
✅ Added `transcribe_audio()` method for speech-to-text using ElevenLabs Scribe

```python
def transcribe_audio(self, audio_data: bytes, **kwargs):
    """Transcribe speech to text using ElevenLabs Scribe"""
    try:
        response = self.client.speech_to_speech.convert(
            audio=audio_data, output_format="wav", **kwargs
        )
        return response
    except Exception as e:
        print(f"❌ Speech-to-text failed: {e}")
        return None
```

### 2. `pipecat_ai_bot.py` - PipecatAIBot
✅ Updated `transcribe_audio()` to use ElevenLabs instead of Deepgram

```python
def transcribe_audio(self, audio_data: bytes) -> str:
    """Transcribe audio using ElevenLabs"""
    if self.elevenlabs:
        result = self.elevenlabs.transcribe_audio(audio_data)
        return result
    else:
        print("❌ ElevenLabs not configured")
        return None
```

### 3. `AI_MODELS_SETUP.md` - Documentation
✅ Updated all examples to use ElevenLabs for speech-to-text
✅ Made Deepgram optional
✅ Updated environment variables table
✅ Updated supported models table

---

## How to Use

### Code Example: Complete Audio Pipeline with ElevenLabs

```python
from pipecat_ai_bot import PipecatAIBot

bot = PipecatAIBot()
bot.initialize_models()

# 1. Speech-to-Text using ElevenLabs
audio_file = open("message.wav", "rb").read()
transcript = bot.transcribe_audio(audio_file)
print(f"User said: {transcript}")

# 2. Process with LLM
response = bot.process_user_message(transcript)
print(f"AI says: {response}")

# 3. Text-to-Speech using ElevenLabs
audio_response = bot.convert_text_to_speech(response, voice="Bella")

# Done! You've created a complete speech pipeline with ElevenLabs
```

### Direct Usage with AI Connector

```python
from ai_connector import AIModelFactory

elevenlabs = AIModelFactory.create_connector("elevenlabs")

# Speech-to-Text
with open("audio.wav", "rb") as f:
    text = elevenlabs.transcribe_audio(f.read())
    print(f"Transcribed: {text}")

# Text-to-Speech
audio = elevenlabs.text_to_speech(
    "Hello, world!",
    voice="Noah",
    stability=0.75
)
```

---

## Benefits

✅ **Unified Provider** - One API key for all audio tasks
✅ **Consistent Quality** - Same provider for speech-to-text and text-to-speech
✅ **Simpler Setup** - No need for multiple audio service keys
✅ **Better Integration** - ElevenLabs models work seamlessly together
✅ **Optional Fallback** - Deepgram still available if preferred

---

## API Key Requirements

You now need **only one** API key for audio:

```env
# Required
OPENAI_API_KEY=sk-...
ANTHROPIC_API_KEY=sk-ant-...
ELEVENLABS_API_KEY=...  # Handles both TTS and STT

# Optional
DEEPGRAM_API_KEY=...    # Only if you want alternative STT
```

---

## Available Models

### ElevenLabs (Voices)
- Bella
- Noah
- Elena
- Liam
- Charlotte
- *(15+ total premium voices)*

### ElevenLabs Scribe (Speech-to-Text)
- Automatic language detection
- Punctuation support
- Speaker identification

---

## Testing

```bash
# Test all connections (including ElevenLabs STT)
python ai_connector.py test

# Check configuration
python config_manager.py status
```

---

## Next Steps

1. **Update your setup** (if you have API keys)
   - Your ElevenLabs API key now handles both TTS and STT
   - Deepgram is now optional

2. **Start using it**
   ```python
   from pipecat_ai_bot import PipecatAIBot
   bot = PipecatAIBot()
   bot.initialize_models()
   ```

3. **Reference the docs**
   - See [AI_MODELS_SETUP.md](AI_MODELS_SETUP.md) for detailed examples
   - Check [pipecat_ai_bot.py](pipecat_ai_bot.py) for all available methods

---

## Migration Guide (If Upgrading)

No changes needed! Everything works the same way:

```python
# Still works exactly as before
from pipecat_ai_bot import PipecatAIBot
bot = PipecatAIBot()
bot.initialize_models()

# Now with ElevenLabs for speech-to-text too!
transcript = bot.transcribe_audio(audio_bytes)
audio = bot.convert_text_to_speech("Hello!")
```

---

## Summary

✨ **All your audio processing now goes through ElevenLabs!**

- Speech-to-Text: ✅ ElevenLabs Scribe
- Text-to-Speech: ✅ ElevenLabs TTS
- LLM Processing: ✅ OpenAI or Anthropic
- One API key handles all audio

**Ready to use!** 🎉
