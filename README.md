# claude-tele-connect

Let Claude Code, Codex, or another AI agent make phone calls from **your Android phone and SIM**. The other person sees your usual number and hears an AI assistant calling on your behalf.

## Quick start

You’ll need an Android 13+ phone with an active SIM, [uv](https://docs.astral.sh/uv/getting-started/installation/) on your computer, and a voice provider such as Gemini Live or OpenAI Realtime.

```sh
uv tool install git+https://github.com/CyberTron957/claude-tele-connect
claude-tele-connect setup
claude-tele-connect status
```

The setup wizard walks you through the voice provider and connecting your phone. Start with USB or use Wireless debugging over Wi-Fi.

## Use it

```sh
claude-tele-connect call "My salon" --goal "Move my haircut appointment to Saturday afternoon"
```

To have your AI agent install and run it for you, copy the prompt in the [AI agent guide](docs/ai.md). That guide also covers the Claude Code plugin.

For phone setup, provider options, and troubleshooting, see [Setup and usage](docs/usage.md).

**Early release.** Real calls have been tested with a Samsung Galaxy M14 5G (Android 15) and Gemini Live on macOS and Windows 11. Bluetooth audio is experimental. Run `claude-tele-connect check` to see what your phone supports.

[MIT License](LICENSE)
