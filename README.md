# claude-tele-connect

Let Claude Code, Codex, or another AI agent make phone calls from **your Android phone and SIM**. The other person sees your usual number and hears an AI assistant calling on your behalf.

**Free to try with Gemini Live.** Get a [Google AI Studio API key](https://aistudio.google.com/apikey) from a project without billing enabled and choose Gemini in setup. The default model (`gemini-3.8-live`) supports audio input and output on the [rate-limited Gemini API free tier](https://aistudio.google.com/docs/pricing). Normal carrier charges still apply.

## Install

**Give [this repo link](https://github.com/CyberTron957/claude-tele-connect) to your agent and ask it to install.**

The [AI agent guide](docs/ai.md) has a copy-paste prompt for Codex and other agents, plus Claude Code plugin instructions.

### Manual install

You’ll need an Android 13+ phone with an active SIM, [uv](https://docs.astral.sh/uv/getting-started/installation/) on your computer, and a voice provider such as Gemini Live or OpenAI Realtime.

```sh
uv tool install git+https://github.com/CyberTron957/claude-tele-connect
claude-tele-connect setup
claude-tele-connect status
```

The setup wizard walks you through the voice provider and connecting your phone. Start with USB (recommended) or use Wireless debugging over Wi-Fi.

## Use it

```sh
claude-tele-connect call "My salon" --goal "Move my haircut appointment to Saturday afternoon"
```

## Supported voice providers

- **Gemini Live** via Google AI Studio or Vertex AI
- **OpenAI Realtime**
- **Grok Voice** via Pipecat
- **Custom pipeline** via Pipecat, with options such as Deepgram, Claude, and ElevenLabs
- **Local pipeline** with Whisper, Ollama, and Kokoro

See [provider configuration](docs/usage.md#voice-providers) and [setup and troubleshooting](docs/usage.md).

## Contribute

If you fixed a bug, open a [pull request](https://github.com/CyberTron957/claude-tele-connect/pulls). If something still fails, [open an issue](https://github.com/CyberTron957/claude-tele-connect/issues/new). Your agent can prepare and submit either with your approval.


[MIT License](LICENSE)
