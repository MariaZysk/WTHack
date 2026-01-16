#!/bin/bash

#############################################################################
# Google Meet + Pipecat AI Bot - Complete Setup & Execution Script
# 
# This script automates:
# 1. Environment validation
# 2. Dependency installation
# 3. Configuration setup
# 4. Service startup (Puppeteer OR Daily.co)
# 5. Health monitoring
#
# Usage: ./pipecat_meet_bot_script.sh [COMMAND] [MODE]
#   COMMAND: setup|start|stop|restart|status|logs|monitor|config|health|clean|help
#   MODE: puppeteer|daily
#############################################################################

set -e  # Exit on error

# Color codes for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Configuration
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_NAME="pipecat-meet-bot"
LOG_DIR="${SCRIPT_DIR}/logs"
PID_FILE="${SCRIPT_DIR}/${PROJECT_NAME}.pid"
CONFIG_FILE="${SCRIPT_DIR}/.env"

# Default mode
MODE="${2:-puppeteer}"
VERBOSE="${VERBOSE:-0}"

#############################################################################
# UTILITY FUNCTIONS
#############################################################################

log_info() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

log_success() {
    echo -e "${GREEN}[✓]${NC} $1"
}

log_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

log_warn() {
    echo -e "${YELLOW}[WARN]${NC} $1"
}

log_debug() {
    if [ "$VERBOSE" = "1" ]; then
        echo -e "${BLUE}[DEBUG]${NC} $1"
    fi
}

#############################################################################
# ENVIRONMENT VALIDATION
#############################################################################

check_system_requirements() {
    log_info "Checking system requirements..."

    # Check Node.js version (for Puppeteer)
    if [ "$MODE" = "puppeteer" ]; then
        if ! command -v node &> /dev/null; then
            log_error "Node.js not found. Install from https://nodejs.org/"
            return 1
        fi
        NODE_VERSION=$(node -v | cut -d'v' -f2 | cut -d'.' -f1)
        if [ "$NODE_VERSION" -lt 16 ]; then
            log_error "Node.js 16+ required (found v$NODE_VERSION)"
            return 1
        fi
        log_success "Node.js $(node -v) ✓"
    fi

    # Check Python version (for Daily.co)
    if [ "$MODE" = "daily" ]; then
        if ! command -v python3 &> /dev/null; then
            log_error "Python 3 not found. Install from https://python.org/"
            return 1
        fi
        if ! python3 -c "import sys; exit(0 if sys.version_info >= (3, 8) else 1)" 2>/dev/null; then
            log_error "Python 3.8+ required"
            return 1
        fi
        log_success "Python $(python3 --version | cut -d' ' -f2) ✓"
    fi

    return 0
}

#############################################################################
# CONFIGURATION SETUP
#############################################################################

create_env_file() {
    if [ -f "$CONFIG_FILE" ]; then
        log_warn "Config file already exists: $CONFIG_FILE"
        read -p "Overwrite? (y/N) " -n 1 -r
        echo
        if [[ ! $REPLY =~ ^[Yy]$ ]]; then
            log_info "Using existing config"
            return 0
        fi
    fi

    log_info "Creating environment configuration..."

    cat > "$CONFIG_FILE" << 'ENVEOF'
# Google Meet + Pipecat AI Bot Configuration
MODE=puppeteer

# PUPPETEER MODE SETTINGS
MEET_URL=https://meet.google.com/abc-def-ghi
BOT_NAME=AI Analyst Bot
HEADLESS=false
WINDOW_WIDTH=1920
WINDOW_HEIGHT=1080

# DAILY.CO MODE SETTINGS
DAILY_API_KEY=your_daily_api_key_here
DAILY_ROOM_URL=https://your-org.daily.co/pipecat-meet-bot

# PIPECAT SERVER SETTINGS
PIPECAT_WS=ws://localhost:8000/audio
PIPECAT_HOST=localhost
PIPECAT_PORT=8000

# STT (Speech-to-Text) CONFIGURATION
STT_PROVIDER=deepgram
DEEPGRAM_API_KEY=your_deepgram_api_key_here
DEEPGRAM_MODEL=nova-2
DEEPGRAM_TIER=nova

ELEVENLABS_API_KEY=your_elevenlabs_api_key_here
ELEVENLABS_STT_MODEL=scribe-2

# LLM (Large Language Model) CONFIGURATION
LLM_PROVIDER=openai
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_MODEL=gpt-3.5-turbo
OPENAI_TEMPERATURE=0.7
OPENAI_MAX_TOKENS=500

ANTHROPIC_API_KEY=your_anthropic_api_key_here
ANTHROPIC_MODEL=claude-3-5-sonnet-20241022

# TTS (Text-to-Speech) CONFIGURATION
TTS_PROVIDER=elevenlabs
ELEVENLABS_TTS_VOICE=Bella
ELEVENLABS_TTS_STABILITY=0.75
ELEVENLABS_TTS_SIMILARITY=0.75

OPENAI_TTS_VOICE=alloy
OPENAI_TTS_MODEL=tts-1-hd

# LOGGING & MONITORING
LOG_LEVEL=INFO
ENABLE_METRICS=true
AUDIO_BITRATE=128000
AUDIO_SAMPLE_RATE=16000
AUDIO_CHANNELS=1

# VAD SETTINGS
VAD_THRESHOLD=0.5
VAD_MIN_SPEECH_DURATION=300
VAD_MIN_SILENCE_DURATION=500

# STORAGE
RECORD_AUDIO=false
SAVE_TRANSCRIPT=true
STORAGE_PATH=./data/transcripts

# DEBUGGING
DEBUG=false
DRY_RUN=false
ENVEOF

    log_success "Configuration file created: $CONFIG_FILE"
    log_warn "Please edit $CONFIG_FILE and add your API keys before running the bot"
    return 1
}

validate_config() {
    log_info "Validating configuration..."

    if [ ! -f "$CONFIG_FILE" ]; then
        log_error "Config file not found: $CONFIG_FILE"
        return 1
    fi

    # shellcheck disable=SC1090
    source "$CONFIG_FILE"

    # Validate connection mode
    if [ "$MODE" = "puppeteer" ]; then
        if [ -z "$MEET_URL" ]; then
            log_error "MEET_URL not configured"
            return 1
        fi
        log_success "Puppeteer mode: $MEET_URL ✓"
    elif [ "$MODE" = "daily" ]; then
        if [ -z "$DAILY_API_KEY" ] || [ "$DAILY_API_KEY" = "your_daily_api_key_here" ]; then
            log_error "DAILY_API_KEY not set or using placeholder"
            return 1
        fi
        log_success "Daily.co mode configured ✓"
    else
        log_error "Unknown MODE: $MODE (use: puppeteer|daily)"
        return 1
    fi

    # Validate Pipecat server connection
    log_info "Validating Pipecat server configuration..."
    if [ -z "$PIPECAT_HOST" ] || [ -z "$PIPECAT_PORT" ]; then
        log_error "PIPECAT_HOST and PIPECAT_PORT must be configured"
        return 1
    fi
    log_success "Pipecat server: ws://$PIPECAT_HOST:$PIPECAT_PORT ✓"

    # Validate STT provider and API key
    log_info "Validating STT provider: $STT_PROVIDER"
    case "$STT_PROVIDER" in
        deepgram)
            if [ -z "$DEEPGRAM_API_KEY" ] || [ "$DEEPGRAM_API_KEY" = "your_deepgram_api_key_here" ]; then
                log_error "DEEPGRAM_API_KEY not set or using placeholder"
                return 1
            fi
            log_success "STT: Deepgram ($DEEPGRAM_MODEL) ✓"
            ;;
        elevenlabs)
            if [ -z "$ELEVENLABS_API_KEY" ] || [ "$ELEVENLABS_API_KEY" = "your_elevenlabs_api_key_here" ]; then
                log_error "ELEVENLABS_API_KEY not set or using placeholder"
                return 1
            fi
            log_success "STT: ElevenLabs ($ELEVENLABS_STT_MODEL) ✓"
            ;;
        *)
            log_error "Unknown STT_PROVIDER: $STT_PROVIDER (use: deepgram|elevenlabs)"
            return 1
            ;;
    esac

    # Validate LLM provider and API key
    log_info "Validating LLM provider: $LLM_PROVIDER"
    case "$LLM_PROVIDER" in
        openai)
            if [ -z "$OPENAI_API_KEY" ] || [ "$OPENAI_API_KEY" = "your_openai_api_key_here" ]; then
                log_error "OPENAI_API_KEY not set or using placeholder"
                return 1
            fi
            log_success "LLM: OpenAI ($OPENAI_MODEL, temp=$OPENAI_TEMPERATURE) ✓"
            ;;
        anthropic)
            if [ -z "$ANTHROPIC_API_KEY" ] || [ "$ANTHROPIC_API_KEY" = "your_anthropic_api_key_here" ]; then
                log_error "ANTHROPIC_API_KEY not set or using placeholder"
                return 1
            fi
            log_success "LLM: Anthropic ($ANTHROPIC_MODEL) ✓"
            ;;
        *)
            log_error "Unknown LLM_PROVIDER: $LLM_PROVIDER (use: openai|anthropic)"
            return 1
            ;;
    esac

    # Validate TTS provider and API key
    log_info "Validating TTS provider: $TTS_PROVIDER"
    case "$TTS_PROVIDER" in
        elevenlabs)
            if [ -z "$ELEVENLABS_API_KEY" ] || [ "$ELEVENLABS_API_KEY" = "your_elevenlabs_api_key_here" ]; then
                log_error "ELEVENLABS_API_KEY not set or using placeholder"
                return 1
            fi
            log_success "TTS: ElevenLabs ($ELEVENLABS_TTS_VOICE, stability=$ELEVENLABS_TTS_STABILITY) ✓"
            ;;
        openai)
            if [ -z "$OPENAI_API_KEY" ] || [ "$OPENAI_API_KEY" = "your_openai_api_key_here" ]; then
                log_error "OPENAI_API_KEY not set or using placeholder"
                return 1
            fi
            log_success "TTS: OpenAI ($OPENAI_TTS_MODEL, voice=$OPENAI_TTS_VOICE) ✓"
            ;;
        *)
            log_error "Unknown TTS_PROVIDER: $TTS_PROVIDER (use: elevenlabs|openai)"
            return 1
            ;;
    esac

    # Configuration summary
    log_info "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    log_success "✓ Configuration VALID"
    log_info "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    log_info "Mode:    $MODE"
    log_info "STT:     $STT_PROVIDER"
    log_info "LLM:     $LLM_PROVIDER"
    log_info "TTS:     $TTS_PROVIDER"
    log_info "Pipecat: ws://$PIPECAT_HOST:$PIPECAT_PORT"
    log_info "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

    return 0
}

#############################################################################
# DEPENDENCY INSTALLATION
#############################################################################

install_dependencies_puppeteer() {
    log_info "Installing Node.js dependencies for Puppeteer mode..."

    if [ ! -f "$SCRIPT_DIR/package.json" ]; then
        log_info "Creating package.json..."
        cat > "$SCRIPT_DIR/package.json" << 'PKGJSONEOF'
{
  "name": "pipecat-meet-bot",
  "version": "1.0.0",
  "type": "module",
  "description": "AI agent for Google Meet analysis with Pipecat",
  "main": "meet-audio-bot.js",
  "scripts": {
    "start": "node meet-audio-bot.js",
    "dev": "node --inspect meet-audio-bot.js"
  },
  "dependencies": {
    "puppeteer": "^22.0.0",
    "puppeteer-extra": "^3.3.0",
    "puppeteer-extra-plugin-stealth": "^2.11.0",
    "puppeteer-stream": "^2.1.0",
    "ws": "^8.16.0",
    "dotenv": "^16.3.1"
  }
}
PKGJSONEOF
    fi

    cd "$SCRIPT_DIR" || return 1
    if command -v npm &> /dev/null; then
        npm install --legacy-peer-deps
        log_success "Node.js dependencies installed ✓"
        return 0
    else
        log_error "npm not found"
        return 1
    fi
}

install_dependencies_daily() {
    log_info "Installing Python dependencies for Daily.co mode..."

    if [ ! -f "$SCRIPT_DIR/requirements.txt" ]; then
        log_info "Creating requirements.txt..."
        cat > "$SCRIPT_DIR/requirements.txt" << 'REQEOF'
daily-python==0.10.0
pipecat-ai==0.33.0
python-dotenv==1.0.0
aiohttp==3.9.0
websockets==12.0
anthropic==0.28.0
openai==1.12.0
deepgram-sdk==3.4.0
elevenlabs==0.2.3
REQEOF
    fi

    if command -v python3 &> /dev/null; then
        python3 -m venv "${SCRIPT_DIR}/venv" 2>/dev/null || true
        # shellcheck disable=SC1091
        source "${SCRIPT_DIR}/venv/bin/activate"
        pip install --upgrade pip
        pip install -r "$SCRIPT_DIR/requirements.txt"
        log_success "Python dependencies installed ✓"
        return 0
    else
        log_error "python3 not found"
        return 1
    fi
}

#############################################################################
# SERVICE STARTUP
#############################################################################

start_puppeteer_bot() {
    log_info "Starting Puppeteer mode (Google Meet bot)..."

    if [ ! -f "$SCRIPT_DIR/meet-audio-bot.js" ]; then
        log_error "meet-audio-bot.js not found"
        return 1
    fi

    mkdir -p "$LOG_DIR"

    log_info "Launching bot... (logs: $LOG_DIR/bot.log)"

    nohup node "$SCRIPT_DIR/meet-audio-bot.js" \
        > "$LOG_DIR/bot.log" 2>&1 &

    BOT_PID=$!
    echo $BOT_PID > "$PID_FILE"

    sleep 2

    if kill -0 "$BOT_PID" 2>/dev/null; then
        log_success "Bot started successfully (PID: $BOT_PID)"
        log_info "Logs: tail -f $LOG_DIR/bot.log"
        return 0
    else
        log_error "Bot failed to start"
        tail -n 20 "$LOG_DIR/bot.log"
        return 1
    fi
}

start_daily_bot() {
    log_info "Starting Daily.co mode (Pipecat pipeline)..."

    if [ ! -f "$SCRIPT_DIR/daily_meet_pipecat.py" ]; then
        log_error "daily_meet_pipecat.py not found"
        return 1
    fi

    mkdir -p "$LOG_DIR"

    log_info "Launching bot... (logs: $LOG_DIR/bot.log)"

    # shellcheck disable=SC1091
    source "${SCRIPT_DIR}/venv/bin/activate" 2>/dev/null || true

    nohup python3 "$SCRIPT_DIR/daily_meet_pipecat.py" \
        > "$LOG_DIR/bot.log" 2>&1 &

    BOT_PID=$!
    echo $BOT_PID > "$PID_FILE"

    sleep 2

    if kill -0 "$BOT_PID" 2>/dev/null; then
        log_success "Bot started successfully (PID: $BOT_PID)"
        log_info "Logs: tail -f $LOG_DIR/bot.log"
        return 0
    else
        log_error "Bot failed to start"
        tail -n 20 "$LOG_DIR/bot.log"
        return 1
    fi
}

#############################################################################
# MONITORING & HEALTH CHECK
#############################################################################

health_check() {
    log_info "Running health checks..."

    if [ ! -f "$PID_FILE" ]; then
        log_warn "No PID file found"
        return 1
    fi

    BOT_PID=$(cat "$PID_FILE")

    if kill -0 "$BOT_PID" 2>/dev/null; then
        log_success "Bot is running (PID: $BOT_PID)"
        return 0
    else
        log_error "Bot is not running"
        if [ -f "$LOG_DIR/bot.log" ]; then
            log_error "Last 10 lines of log:"
            tail -n 10 "$LOG_DIR/bot.log"
        fi
        return 1
    fi
}

#############################################################################
# CLEANUP & SHUTDOWN
#############################################################################

stop_bot() {
    log_info "Stopping bot..."

    if [ ! -f "$PID_FILE" ]; then
        log_warn "No PID file found"
        return 0
    fi

    BOT_PID=$(cat "$PID_FILE")

    if kill -0 "$BOT_PID" 2>/dev/null; then
        log_info "Sending SIGTERM to PID $BOT_PID..."
        kill "$BOT_PID"

        for i in {1..10}; do
            if ! kill -0 "$BOT_PID" 2>/dev/null; then
                log_success "Bot stopped gracefully"
                rm -f "$PID_FILE"
                return 0
            fi
            sleep 1
        done

        log_warn "Force killing bot..."
        kill -9 "$BOT_PID" 2>/dev/null || true
        rm -f "$PID_FILE"
        log_success "Bot force stopped"
    else
        log_warn "Bot not running"
        rm -f "$PID_FILE"
    fi
}

restart_bot() {
    stop_bot
    sleep 2
    if [ "$MODE" = "puppeteer" ]; then
        start_puppeteer_bot
    else
        start_daily_bot
    fi
}

#############################################################################
# MAIN EXECUTION FLOW
#############################################################################

show_help() {
    cat << 'HELPEOF'
Usage: ./pipecat_meet_bot_script.sh [COMMAND] [MODE]

COMMANDS:
    setup           Initialize and install dependencies
    start           Start the bot
    stop            Stop the bot
    restart         Restart the bot
    status          Check bot status
    logs            View bot logs
    config          Edit configuration
    health          Run health checks
    clean           Remove generated files
    help            Show this help message

MODES:
    puppeteer       Use Puppeteer + WebSocket (Node.js)
    daily           Use Daily.co SDK (Python)

EXAMPLES:
    ./pipecat_meet_bot_script.sh setup puppeteer
    ./pipecat_meet_bot_script.sh start puppeteer
    ./pipecat_meet_bot_script.sh stop
    ./pipecat_meet_bot_script.sh logs

HELPEOF
}

main() {
    local command="${1:-help}"
    
    case "$command" in
        setup)
            log_info "Setting up $MODE mode..."
            check_system_requirements || exit 1
            create_env_file || log_warn "Please configure API keys in $CONFIG_FILE"
            
            if [ "$MODE" = "puppeteer" ]; then
                install_dependencies_puppeteer || exit 1
            else
                install_dependencies_daily || exit 1
            fi
            
            log_success "Setup complete!"
            ;;

        start)
            validate_config || exit 1
            if [ "$MODE" = "puppeteer" ]; then
                start_puppeteer_bot
            else
                start_daily_bot
            fi
            ;;

        stop)
            stop_bot
            ;;

        restart)
            restart_bot
            ;;

        status|health)
            health_check
            ;;

        logs)
            if [ -f "$LOG_DIR/bot.log" ]; then
                tail -n 50 "$LOG_DIR/bot.log"
            else
                log_error "Log file not found"
                return 1
            fi
            ;;

        config)
            log_info "Opening configuration file..."
            if command -v nano &> /dev/null; then
                nano "$CONFIG_FILE"
            elif command -v vim &> /dev/null; then
                vim "$CONFIG_FILE"
            else
                log_error "No editor found (nano/vim)"
                return 1
            fi
            ;;

        clean)
            log_info "Cleaning up..."
            stop_bot
            rm -rf "$LOG_DIR"
            rm -f "$PID_FILE"
            log_success "Cleanup complete"
            ;;

        help|--help|-h)
            show_help
            ;;

        *)
            log_error "Unknown command: $command"
            show_help
            exit 1
            ;;
    esac
}

trap 'echo ""; log_info "Interrupted"; exit 130' INT TERM

main "$@"
