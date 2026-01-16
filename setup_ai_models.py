#!/usr/bin/env python3
"""
Quick Setup Script for AI Model Connections
Run this to configure all API keys in one go
"""

import sys
import os
from pathlib import Path

# Add current directory to path
sys.path.insert(0, str(Path(__file__).parent))

from config_manager import ConfigManager
from ai_connector import AIModelFactory, test_all_connections


def print_banner():
    """Print welcome banner"""
    banner = """
    ╔══════════════════════════════════════════════════════════════╗
    ║       🤖 AI Models Setup - Pipecat Meet Bot                  ║
    ║                                                              ║
    ║  Configure API keys for AI models in seconds!               ║
    ╚══════════════════════════════════════════════════════════════╝
    """
    print(banner)


def main():
    """Main setup flow"""
    print_banner()

    config = ConfigManager()

    # Step 1: Show current status
    print("Step 1: Checking current configuration...\n")
    config.display_status()

    # Step 2: Ask to configure
    response = input(
        "Would you like to configure API keys? (y/n): "
    ).strip().lower()
    if response == "y":
        config.setup_wizard()

    # Step 3: Test connections
    print("\nStep 2: Testing connections...\n")
    test_all_connections()

    # Step 4: Show help
    print("\n" + "=" * 60)
    print("✨ Next Steps:")
    print("=" * 60)
    print("""
1. Check configuration status:
   python config_manager.py status

2. Test connections anytime:
   python ai_connector.py test

3. Use in your code:
   from ai_connector import AIModelFactory
   
   # Create a connector
   openai = AIModelFactory.create_connector("openai")
   
   # Test and use
   if openai.test_connection():
       response = openai.create_completion("What is AI?")
       print(response)

4. Available services:
   - openai (GPT-4, GPT-4o, GPT-4o-mini)
   - anthropic (Claude)
   - deepgram (Speech-to-Text)
   - elevenlabs (Text-to-Speech)

    """)
    print("=" * 60 + "\n")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⛔ Setup cancelled")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        sys.exit(1)
