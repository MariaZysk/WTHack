#!/usr/bin/env python3
"""
Comprehensive AI Integration Test Suite
Validates all AI providers and their API keys
"""

import os
import sys
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent))

from ai_connector import AIModelFactory, test_all_connections
from config_manager import ConfigManager


class IntegrationValidator:
    """Validates AI model integration completeness"""

    def __init__(self):
        self.config = ConfigManager()
        self.results = {}
        self.errors = []

    def check_env_variables(self):
        """Check if all required environment variables are set"""
        print("\n" + "="*70)
        print("🔍 Checking Environment Variables")
        print("="*70)

        required_vars = {
            "DEEPGRAM_API_KEY": "Speech-to-Text (Deepgram)",
            "ELEVENLABS_API_KEY": "Text-to-Speech / Speech-to-Text (ElevenLabs)",
            "OPENAI_API_KEY": "LLM and TTS (OpenAI)",
            "ANTHROPIC_API_KEY": "LLM (Anthropic)",
            "PIPECAT_HOST": "Pipecat Server Host",
            "PIPECAT_PORT": "Pipecat Server Port",
            "STT_PROVIDER": "Speech-to-Text Provider",
            "LLM_PROVIDER": "Language Model Provider",
            "TTS_PROVIDER": "Text-to-Speech Provider",
        }

        env_status = {}
        for var, description in required_vars.items():
            value = os.getenv(var, "").strip()
            is_set = bool(value) and value != f"your_{var.lower()}_here"
            status = "✓" if is_set else "✗"
            display_value = f"{value[:20]}..." if len(value) > 20 else value
            print(f"  {status} {var:25} | {description:40} | {display_value}")
            env_status[var] = is_set

        missing = [var for var, is_set in env_status.items() if not is_set]
        if missing:
            self.errors.append(f"Missing/placeholder variables: {', '.join(missing)}")
        
        self.results["env_variables"] = env_status
        return len(missing) == 0

    def check_provider_configuration(self):
        """Check if providers are correctly configured"""
        print("\n" + "="*70)
        print("⚙️  Checking Provider Configuration")
        print("="*70)

        stt_provider = os.getenv("STT_PROVIDER", "").lower()
        llm_provider = os.getenv("LLM_PROVIDER", "").lower()
        tts_provider = os.getenv("TTS_PROVIDER", "").lower()

        valid_stt = stt_provider in ["deepgram", "elevenlabs"]
        valid_llm = llm_provider in ["openai", "anthropic"]
        valid_tts = tts_provider in ["elevenlabs", "openai"]

        print(f"  STT Provider: {stt_provider:20} | Valid: {'✓' if valid_stt else '✗'}")
        print(f"  LLM Provider: {llm_provider:20} | Valid: {'✓' if valid_llm else '✗'}")
        print(f"  TTS Provider: {tts_provider:20} | Valid: {'✓' if valid_tts else '✗'}")

        if not valid_stt:
            self.errors.append(f"Invalid STT_PROVIDER: {stt_provider}")
        if not valid_llm:
            self.errors.append(f"Invalid LLM_PROVIDER: {llm_provider}")
        if not valid_tts:
            self.errors.append(f"Invalid TTS_PROVIDER: {tts_provider}")

        provider_config = {
            "stt": (stt_provider, valid_stt),
            "llm": (llm_provider, valid_llm),
            "tts": (tts_provider, valid_tts),
        }
        self.results["providers"] = provider_config

        return valid_stt and valid_llm and valid_tts

    def check_api_keys_for_providers(self):
        """Check if required API keys are set for selected providers"""
        print("\n" + "="*70)
        print("🔑 Checking API Keys for Selected Providers")
        print("="*70)

        stt_provider = os.getenv("STT_PROVIDER", "").lower()
        llm_provider = os.getenv("LLM_PROVIDER", "").lower()
        tts_provider = os.getenv("TTS_PROVIDER", "").lower()

        key_checks = {}

        # STT Provider Keys
        if stt_provider == "deepgram":
            has_key = bool(os.getenv("DEEPGRAM_API_KEY"))
            print(f"  Deepgram STT:     {'✓' if has_key else '✗'}")
            key_checks["deepgram"] = has_key
            if not has_key:
                self.errors.append("Deepgram API key missing for STT")

        elif stt_provider == "elevenlabs":
            has_key = bool(os.getenv("ELEVENLABS_API_KEY"))
            print(f"  ElevenLabs STT:   {'✓' if has_key else '✗'}")
            key_checks["elevenlabs_stt"] = has_key
            if not has_key:
                self.errors.append("ElevenLabs API key missing for STT")

        # LLM Provider Keys
        if llm_provider == "openai":
            has_key = bool(os.getenv("OPENAI_API_KEY"))
            print(f"  OpenAI LLM:       {'✓' if has_key else '✗'}")
            key_checks["openai"] = has_key
            if not has_key:
                self.errors.append("OpenAI API key missing for LLM")

        elif llm_provider == "anthropic":
            has_key = bool(os.getenv("ANTHROPIC_API_KEY"))
            print(f"  Anthropic LLM:    {'✓' if has_key else '✗'}")
            key_checks["anthropic"] = has_key
            if not has_key:
                self.errors.append("Anthropic API key missing for LLM")

        # TTS Provider Keys
        if tts_provider == "elevenlabs":
            has_key = bool(os.getenv("ELEVENLABS_API_KEY"))
            print(f"  ElevenLabs TTS:   {'✓' if has_key else '✗'}")
            key_checks["elevenlabs_tts"] = has_key
            if not has_key:
                self.errors.append("ElevenLabs API key missing for TTS")

        elif tts_provider == "openai":
            has_key = bool(os.getenv("OPENAI_API_KEY"))
            print(f"  OpenAI TTS:       {'✓' if has_key else '✗'}")
            key_checks["openai_tts"] = has_key
            if not has_key:
                self.errors.append("OpenAI API key missing for TTS")

        self.results["api_keys"] = key_checks
        return all(key_checks.values())

    def test_connectors(self):
        """Test actual connectors"""
        print("\n" + "="*70)
        print("🧪 Testing AI Connectors")
        print("="*70)

        connector_results = {}
        
        # Test OpenAI
        try:
            connector = AIModelFactory.create_connector("openai")
            if connector:
                result = connector.test_connection()
                connector_results["openai"] = result
        except Exception as e:
            print(f"  ❌ OpenAI: {e}")
            connector_results["openai"] = False

        # Test Anthropic
        try:
            connector = AIModelFactory.create_connector("anthropic")
            if connector:
                result = connector.test_connection()
                connector_results["anthropic"] = result
        except Exception as e:
            print(f"  ❌ Anthropic: {e}")
            connector_results["anthropic"] = False

        # Test Deepgram
        try:
            connector = AIModelFactory.create_connector("deepgram")
            if connector:
                result = connector.test_connection()
                connector_results["deepgram"] = result
        except Exception as e:
            print(f"  ❌ Deepgram: {e}")
            connector_results["deepgram"] = False

        # Test ElevenLabs
        try:
            connector = AIModelFactory.create_connector("elevenlabs")
            if connector:
                result = connector.test_connection()
                connector_results["elevenlabs"] = result
        except Exception as e:
            print(f"  ❌ ElevenLabs: {e}")
            connector_results["elevenlabs"] = False

        self.results["connectors"] = connector_results
        return connector_results

    def check_pipecat_server(self):
        """Check Pipecat server configuration"""
        print("\n" + "="*70)
        print("🖥️  Checking Pipecat Server Configuration")
        print("="*70)

        host = os.getenv("PIPECAT_HOST", "localhost")
        port = os.getenv("PIPECAT_PORT", "8000")
        
        print(f"  Host: {host}")
        print(f"  Port: {port}")
        print(f"  WebSocket URL: ws://{host}:{port}/audio")

        self.results["pipecat"] = {"host": host, "port": port}
        return True

    def generate_report(self):
        """Generate validation report"""
        print("\n\n" + "="*70)
        print("📋 INTEGRATION VALIDATION REPORT")
        print("="*70)

        print("\n✅ CHECKS PASSED:")
        if all(os.getenv(var) for var in ["PIPECAT_HOST", "PIPECAT_PORT"]):
            print("  ✓ Pipecat server configured")

        provider_valid = self.results.get("providers", {})
        if all(v[1] for v in provider_valid.values()):
            print("  ✓ All providers configured correctly")

        print("\n⚠️  ISSUES FOUND:")
        if self.errors:
            for error in self.errors:
                print(f"  ✗ {error}")
        else:
            print("  ✓ No issues found")

        print("\n📊 CONFIGURATION SUMMARY:")
        print(f"  STT Provider:  {os.getenv('STT_PROVIDER', 'N/A')}")
        print(f"  LLM Provider:  {os.getenv('LLM_PROVIDER', 'N/A')}")
        print(f"  TTS Provider:  {os.getenv('TTS_PROVIDER', 'N/A')}")
        print(f"  Pipecat:       ws://{os.getenv('PIPECAT_HOST', 'localhost')}:{os.getenv('PIPECAT_PORT', '8000')}")

        print("\n" + "="*70)
        if self.errors:
            print("❌ VALIDATION FAILED - See issues above")
            return False
        else:
            print("✅ VALIDATION SUCCESSFUL - All systems ready")
            return True

    def validate(self):
        """Run complete validation"""
        print("\n" + "█"*70)
        print("█  AI MODEL INTEGRATION VALIDATOR")
        print("█"*70)

        all_ok = True
        all_ok &= self.check_env_variables()
        all_ok &= self.check_provider_configuration()
        all_ok &= self.check_api_keys_for_providers()
        self.check_pipecat_server()
        
        success = self.generate_report()
        
        return success and all_ok


def main():
    """Main entry point"""
    validator = IntegrationValidator()
    success = validator.validate()
    
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
