"""
Integration example for using AI connectors with Pipecat Meet Bot
This shows how to integrate the AI model connections into your bot
"""

from ai_connector import AIModelFactory
from config_manager import ConfigManager


class PipecatAIBot:
    """AI Bot for Pipecat with simple API key setup"""

    def __init__(self):
        self.config = ConfigManager()
        self.openai = None
        self.anthropic = None
        self.deepgram = None
        self.elevenlabs = None

    def initialize_models(self, models: list = None):
        """
        Initialize AI models
        
        Args:
            models: List of models to initialize (default: all)
                    Options: ['openai', 'anthropic', 'deepgram', 'elevenlabs']
        """
        if models is None:
            models = ["openai", "anthropic", "deepgram", "elevenlabs"]

        print("🤖 Initializing AI Models...")
        print("-" * 60)

        for model in models:
            try:
                connector = AIModelFactory.create_connector(model)
                if connector and connector.test_connection():
                    if model == "openai":
                        self.openai = connector
                    elif model == "anthropic":
                        self.anthropic = connector
                    elif model == "deepgram":
                        self.deepgram = connector
                    elif model == "elevenlabs":
                        self.elevenlabs = connector
                    print(f"✅ {model.upper()} ready")
                else:
                    print(f"⚠️  {model.upper()} not available")
            except Exception as e:
                print(f"❌ {model.upper()}: {e}")

        print("-" * 60)
        print("✨ AI Bot initialized!\n")

    def process_user_message(self, user_message: str, model: str = "openai") -> str:
        """
        Process user message with LLM
        
        Args:
            user_message: User's input
            model: Which LLM to use ('openai' or 'anthropic')
            
        Returns:
            AI response
        """
        if model == "openai" and self.openai:
            return self.openai.create_completion(user_message)
        elif model == "anthropic" and self.anthropic:
            return self.anthropic.create_completion(user_message)
        else:
            print(f"❌ {model} not available")
            return None

    def convert_text_to_speech(self, text: str, voice: str = "Bella") -> bytes:
        """Convert text to speech using ElevenLabs"""
        if self.elevenlabs:
            return self.elevenlabs.text_to_speech(text, voice=voice)
        else:
            print("❌ ElevenLabs not configured")
            return None

    def transcribe_audio(self, audio_data: bytes, model: str = "nova-2") -> str:
        """Transcribe audio using Deepgram"""
        if self.deepgram:
            result = self.deepgram.transcribe_audio(audio_data, model=model)
            return result
        else:
            print("❌ Deepgram not configured")
            return None

    def get_available_models(self) -> dict:
        """Get list of available models and services"""
        available = {}

        if self.openai:
            available["openai"] = self.openai.get_models()
        if self.anthropic:
            available["anthropic"] = self.anthropic.get_models()
        if self.deepgram:
            available["deepgram"] = self.deepgram.get_models()
        if self.elevenlabs:
            available["elevenlabs"] = self.elevenlabs.get_models()

        return available


# Example usage
if __name__ == "__main__":
    # 1. Create bot instance
    bot = PipecatAIBot()

    # 2. Initialize models (will use .env for API keys)
    bot.initialize_models()

    # 3. Get available models
    print("📦 Available Models:")
    print("-" * 60)
    available = bot.get_available_models()
    for service, models in available.items():
        print(f"\n{service.upper()}:")
        for model in models[:3]:  # Show first 3
            print(f"  - {model}")
    print("-" * 60 + "\n")

    # 4. Example: Process user input
    if bot.openai:
        print("💬 Testing conversation:")
        print("-" * 60)

        user_input = "What is a Pipecat?"
        print(f"User: {user_input}")

        response = bot.process_user_message(user_input, model="openai")
        print(f"AI: {response}\n")

    # 5. Example: Text to speech
    if bot.elevenlabs:
        print("🔊 Text-to-Speech Test:")
        print("-" * 60)
        text = "Hello, I am your AI assistant powered by Pipecat"
        print(f"Converting: '{text}'")

        audio = bot.convert_text_to_speech(text, voice="Bella")
        if audio:
            print(f"✅ Audio generated ({len(audio)} bytes)\n")

    print("✨ All systems operational!")
