"""
Configuration Manager for AI Model Connections
Handles API key setup, validation, and secure storage
"""

import os
import json
from pathlib import Path
from typing import Optional, Dict, Any
from dotenv import load_dotenv, set_key


class ConfigManager:
    """Manages configuration for AI models and services"""

    def __init__(self, config_dir: str = "."):
        self.config_dir = Path(config_dir)
        self.env_file = self.config_dir / ".env"
        load_dotenv(self.env_file)

    def set_api_key(self, service: str, api_key: str) -> bool:
        """
        Set API key for a service
        
        Args:
            service: Service name (e.g., 'OPENAI', 'ANTHROPIC', 'DEEPGRAM')
            api_key: API key to set
            
        Returns:
            True if successful
        """
        if not api_key:
            print(f"❌ Empty API key for {service}")
            return False

        key_name = f"{service}_API_KEY"
        set_key(str(self.env_file), key_name, api_key)
        os.environ[key_name] = api_key
        print(f"✅ API key set for {service}")
        return True

    def get_api_key(self, service: str) -> Optional[str]:
        """Get API key for a service"""
        key_name = f"{service}_API_KEY"
        return os.getenv(key_name)

    def validate_api_key(self, service: str) -> bool:
        """Validate that API key is configured"""
        api_key = self.get_api_key(service)
        if not api_key:
            print(f"❌ {service}_API_KEY not configured")
            return False
        if api_key.startswith("your_"):
            print(f"❌ {service}_API_KEY not properly set (placeholder detected)")
            return False
        print(f"✅ {service} API key found")
        return True

    def setup_wizard(self):
        """Interactive setup wizard for API keys"""
        print("\n" + "=" * 60)
        print("🤖 AI Models Configuration Wizard")
        print("=" * 60)

        services = {
            "OPENAI": "OpenAI (GPT-4, GPT-4o, etc.)",
            "ANTHROPIC": "Anthropic (Claude)",
            "DEEPGRAM": "Deepgram (Speech-to-Text)",
            "ELEVENLABS": "ElevenLabs (Text-to-Speech & STT)",
        }

        for service_key, service_name in services.items():
            print(f"\n📝 Configure {service_name}")
            print(f"   (Leave empty to skip)")

            api_key = input(f"   Enter {service_key} API key: ").strip()
            if api_key:
                self.set_api_key(service_key, api_key)
            else:
                print(f"   ⏭️  Skipped {service_name}")

        print("\n" + "=" * 60)
        print("✨ Configuration complete!")
        print(f"📁 Saved to: {self.env_file}")
        print("=" * 60 + "\n")

    def get_config_summary(self) -> Dict[str, Any]:
        """Get summary of configured services"""
        services = ["OPENAI", "ANTHROPIC", "DEEPGRAM", "ELEVENLABS"]
        summary = {}

        for service in services:
            api_key = self.get_api_key(service)
            if api_key:
                summary[service] = {
                    "configured": True,
                    "key_preview": api_key[:8] + "***" + api_key[-4:],
                }
            else:
                summary[service] = {"configured": False}

        return summary

    def display_status(self):
        """Display configuration status"""
        summary = self.get_config_summary()

        print("\n" + "=" * 60)
        print("📊 Configuration Status")
        print("=" * 60)

        for service, status in summary.items():
            if status["configured"]:
                print(f"✅ {service:<15} {status['key_preview']}")
            else:
                print(f"❌ {service:<15} Not configured")

        print("=" * 60 + "\n")


if __name__ == "__main__":
    import sys

    config = ConfigManager()

    if len(sys.argv) > 1:
        if sys.argv[1] == "setup":
            config.setup_wizard()
        elif sys.argv[1] == "status":
            config.display_status()
        else:
            print("Usage: python config_manager.py [setup|status]")
    else:
        config.display_status()
