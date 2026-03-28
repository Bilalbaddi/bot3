# Voice Appointment Bot

A voice-driven Telegram bot for rural healthcare appointment scheduling.

## Prerequisites

1. **Python 3.10+**
2. **OpenAI API Key** — for Speech-to-Text via Whisper API (https://platform.openai.com/api-keys)
3. **Hugging Face API Token** — for Text-to-Speech via Voxtral API (https://huggingface.co/settings/tokens)

> ⚠️ **No local model downloads, no ffmpeg, no GPU required.** Both STT and TTS run via remote APIs.

## Setup

1. Clone the repo:
   ```bash
   git clone <repo-url>
   cd voice_appointment_bot
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # Linux/macOS
   venv\Scripts\activate     # Windows
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Create your `.env` file:
   ```bash
   cp .env.example .env
   ```
   Fill in all values in `.env` (see `.env.example` for descriptions).

5. **OpenAI API Key Setup (for STT):**
   - Go to https://platform.openai.com/api-keys
   - Create a new secret key
   - Set `OPENAI_API_KEY=<your-key>` in `.env`
   - Ensure your OpenAI account has credits / billing enabled

6. **Hugging Face Token Setup (for TTS):**
   - Go to https://huggingface.co/settings/tokens
   - Create a token with `read` permissions
   - Set `HF_API_TOKEN=<your-token>` in `.env`

7. **Gmail App Password Setup:**
   - Go to https://myaccount.google.com/security
   - Enable 2-Step Verification
   - Go to https://myaccount.google.com/apppasswords
   - Create an App Password for "Mail"
   - Use this 16-character password as `GMAIL_APP_PASSWORD`

8. **Telegram Bot Setup:**
   - Open @BotFather on Telegram
   - Send `/newbot`, follow prompts
   - Copy the token to `TELEGRAM_BOT_TOKEN` in `.env`

9. **For public doctor email links** (doctor must click links from outside your local network):
   - Install ngrok: https://ngrok.com/download
   - Run: `ngrok http 5050`
   - Copy the HTTPS URL (e.g., `https://abc123.ngrok-free.app`)
   - Set `WEBHOOK_BASE_URL=https://abc123.ngrok-free.app` in `.env`

## Running

```bash
python main.py
```

The bot starts polling and Flask server starts on port 5050.

## Usage

1. Open Telegram, search for your bot
2. Send `/start`
3. Follow voice prompts — you can send voice messages OR type responses
4. After completing all fields, doctor receives an email
5. Doctor clicks Confirm or Reschedule in the email
6. Patient receives a voice confirmation on Telegram

## File Structure

- `excel/appointments.xlsx` — All appointment data (auto-created)
- `temp_audio/` — Temporary audio files (auto-deleted after use)
- `email_module/templates/` — HTML email templates
