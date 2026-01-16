#!/usr/bin/env bash
# Integration with pipecat_meet_bot_script.sh
# This extends the existing script with AI model configuration

# Source the AI setup functions
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "🤖 Pipecat AI Bot - Extended Setup"
echo "=================================="
echo ""

# Check if Python AI system exists
if [ -f "$SCRIPT_DIR/config_manager.py" ]; then
    echo "✅ AI model system detected"
    echo ""
    echo "Setting up AI models..."
    echo ""
    
    # Run Python setup
    cd "$SCRIPT_DIR"
    python3 setup_ai_models.py
    
    echo ""
    echo "✨ AI Models configured!"
    echo ""
    echo "Next steps:"
    echo "1. Run the bot with your chosen mode:"
    echo "   ./pipecat_meet_bot_script.sh start puppeteer"
    echo "   OR"
    echo "   ./pipecat_meet_bot_script.sh start daily"
    echo ""
    echo "2. The AI models will be available through:"
    echo "   - from ai_connector import AIModelFactory"
    echo "   - from pipecat_ai_bot import PipecatAIBot"
    echo ""
else
    echo "❌ AI model system not found!"
    echo "Please ensure config_manager.py is in the script directory"
fi
