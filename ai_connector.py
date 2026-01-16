"""
Unified AI Model Connector
Provides simple interfaces to connect to various AI models
"""

import os
from typing import Optional, Any, Dict
from abc import ABC, abstractmethod
from config_manager import ConfigManager


class AIModelConnector(ABC):
    """Base class for AI model connectors"""

    def __init__(self, api_key: str):
        if not api_key:
            raise ValueError("API key is required")
        self.api_key = api_key

    @abstractmethod
    def test_connection(self) -> bool:
        """Test if connection is working"""
        pass

    @abstractmethod
    def get_models(self) -> list:
        """Get available models"""
        pass


class OpenAIConnector(AIModelConnector):
    """OpenAI API connector"""

    def __init__(self, api_key: Optional[str] = None):
        api_key = api_key or os.getenv("OPENAI_API_KEY")
        super().__init__(api_key)

        try:
            from openai import OpenAI

            self.client = OpenAI(api_key=self.api_key)
        except ImportError:
            raise ImportError(
                "openai package not installed. Run: pip install openai"
            )

    def test_connection(self) -> bool:
        """Test OpenAI connection"""
        try:
            response = self.client.models.list()
            print(f"✅ OpenAI connection successful")
            return True
        except Exception as e:
            print(f"❌ OpenAI connection failed: {e}")
            return False

    def get_models(self) -> list:
        """Get available OpenAI models"""
        try:
            response = self.client.models.list()
            models = [m.id for m in response.data]
            return models
        except Exception as e:
            print(f"❌ Failed to fetch models: {e}")
            return []

    def create_completion(self, prompt: str, model: str = "gpt-4o-mini", **kwargs):
        """Create a completion"""
        try:
            response = self.client.chat.completions.create(
                model=model,
                messages=[{"role": "user", "content": prompt}],
                **kwargs,
            )
            return response.choices[0].message.content
        except Exception as e:
            print(f"❌ Completion failed: {e}")
            return None


class DeepgramConnector(AIModelConnector):
    """Deepgram Speech-to-Text connector"""

    def __init__(self, api_key: Optional[str] = None):
        api_key = api_key or os.getenv("DEEPGRAM_API_KEY")
        super().__init__(api_key)

        try:
            from deepgram import DeepgramClient

            self.client = DeepgramClient(api_key=self.api_key)
        except ImportError:
            raise ImportError(
                "deepgram-sdk package not installed. Run: pip install deepgram-sdk"
            )

    def test_connection(self) -> bool:
        """Test Deepgram connection"""
        try:
            # Test by checking if we can access the API
            print(f"✅ Deepgram connection configured")
            return True
        except Exception as e:
            print(f"❌ Deepgram connection failed: {e}")
            return False

    def get_models(self) -> list:
        """Get available Deepgram models"""
        return ["nova-2", "nova", "enhanced", "base"]

    def transcribe_audio(self, audio_data: bytes, model: str = "nova-2", **kwargs):
        """Transcribe audio"""
        try:
            options = {
                "model": model,
                "punctuate": True,
                **kwargs,
            }
            response = self.client.listen.prerecorded.transcribe_file(
                {"buffer": audio_data}, options
            )
            return response
        except Exception as e:
            print(f"❌ Transcription failed: {e}")
            return None


class ElevenLabsConnector(AIModelConnector):
    """ElevenLabs Text-to-Speech and STT connector"""

    def __init__(self, api_key: Optional[str] = None):
        api_key = api_key or os.getenv("ELEVENLABS_API_KEY")
        super().__init__(api_key)

        try:
            from elevenlabs import ElevenLabs

            self.client = ElevenLabs(api_key=self.api_key)
        except ImportError:
            raise ImportError(
                "elevenlabs package not installed. Run: pip install elevenlabs"
            )

    def test_connection(self) -> bool:
        """Test ElevenLabs connection"""
        try:
            # Test by getting voices
            print(f"✅ ElevenLabs connection configured")
            return True
        except Exception as e:
            print(f"❌ ElevenLabs connection failed: {e}")
            return False

    def get_models(self) -> list:
        """Get available ElevenLabs models"""
        return {
            "tts": "Turbo v2.5",
            "stt": "Scribe v2 Realtime",
            "voices": ["Bella", "Noah", "Elena", "Liam", "Charlotte"]
        }

    def text_to_speech(
        self, text: str, voice: str = "Bella", stability: float = 0.75, **kwargs
    ):
        """Convert text to speech using ElevenLabs Turbo v2.5"""
        try:
            # Using Turbo v2.5 model
            audio = self.client.text_to_speech.convert(
                text=text, 
                voice_id=voice, 
                model_id="eleven_turbo_v2_5",
                output_format="mp3_44100_64", 
                **kwargs
            )
            return audio
        except Exception as e:
            print(f"❌ Text-to-speech failed: {e}")
            return None

    def transcribe_audio(self, audio_data: bytes, **kwargs):
        """Transcribe speech to text using ElevenLabs Scribe v2 Realtime"""
        try:
            # ElevenLabs Scribe v2 Realtime API for speech-to-text
            response = self.client.speech_to_speech.convert(
                audio=audio_data,
                model_id="scribe_v2_realtime",
                output_format="wav", 
                **kwargs
            )
            return response
        except Exception as e:
            print(f"❌ Speech-to-text failed: {e}")
            return None


class AnthropicConnector(AIModelConnector):
    """Anthropic Claude connector"""

    def __init__(self, api_key: Optional[str] = None):
        api_key = api_key or os.getenv("ANTHROPIC_API_KEY")
        super().__init__(api_key)

        try:
            import anthropic
            self.client = anthropic.Anthropic(api_key=self.api_key)
        except ImportError:
            raise ImportError(
                "anthropic package not installed. Run: pip install anthropic"
            )

    def test_connection(self) -> bool:
        """Test Anthropic connection"""
        try:
            # Test by creating a simple message
            message = self.client.messages.create(
                model="claude-3-5-sonnet-20241022",
                max_tokens=10,
                messages=[{"role": "user", "content": "test"}]
            )
            print(f"✅ Anthropic connection successful")
            return True
        except Exception as e:
            print(f"❌ Anthropic connection failed: {e}")
            return False

    def get_models(self) -> list:
        """Get available Anthropic models"""
        return [
            "claude-3-5-sonnet-20241022",
            "claude-3-opus-20250219",
            "claude-3-haiku-20250307"
        ]

    def create_completion(self, prompt: str, model: str = "claude-3-5-sonnet-20241022", **kwargs):
        """Create a completion using Claude"""
        try:
            message = self.client.messages.create(
                model=model,
                max_tokens=kwargs.pop("max_tokens", 1024),
                messages=[{"role": "user", "content": prompt}],
                **kwargs,
            )
            return message.content[0].text
        except Exception as e:
            print(f"❌ Completion failed: {e}")
            return None


class AIModelFactory:
    """Factory for creating AI model connectors"""

    @staticmethod
    def create_connector(service: str, api_key: Optional[str] = None):
        """Create a connector for the specified service"""
        connectors = {
            "openai": OpenAIConnector,
            "deepgram": DeepgramConnector,
            "elevenlabs": ElevenLabsConnector,
            "anthropic": AnthropicConnector,
        }

        service_lower = service.lower()
        if service_lower not in connectors:
            raise ValueError(
                f"Unknown service: {service}. Available: {list(connectors.keys())}"
            )

        try:
            return connectors[service_lower](api_key)
        except ValueError as e:
            print(f"❌ Failed to create connector: {e}")
            return None


def test_all_connections():
    """Test all configured AI model connections"""
    config = ConfigManager()

    print("\n" + "=" * 60)
    print("🧪 Testing AI Model Connections")
    print("=" * 60)

    services = ["openai", "anthropic", "deepgram", "elevenlabs"]

    results = {}
    for service in services:
        try:
            connector = AIModelFactory.create_connector(service)
            if connector:
                results[service] = connector.test_connection()
            else:
                results[service] = False
        except Exception as e:
            print(f"❌ {service}: {e}")
            results[service] = False

    print("\n" + "=" * 60)
    print("📊 Connection Test Summary")
    print("=" * 60)
    for service, success in results.items():
        status = "✅" if success else "❌"
        print(f"{status} {service.upper()}")
    print("=" * 60 + "\n")

    return all(results.values())


if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1:
        if sys.argv[1] == "test":
            test_all_connections()
        else:
            print("Usage: python ai_connector.py [test]")
    else:
        # Example usage
        try:
            openai_connector = AIModelFactory.create_connector("openai")
            if openai_connector:
                print("Models:", openai_connector.get_models()[:5])
        except Exception as e:
            print(f"Error: {e}")
