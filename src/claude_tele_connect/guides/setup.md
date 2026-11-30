# Set up claude-tele-connect (agent guide)

The tool is installed. Goal: get from here to one successful test call. You run every command yourself; the user only does
what needs their hands: taps on the phone, pasting API keys into a local form, and approving the test
call. Tell the user in one or two lines what you did and what is next. Never ask for an API key in the
chat, and never put one on a command line.

(`claude-tele-connect setup` with no options is an interactive wizard for people at a terminal. You can't
answer its prompts, so use the commands below instead. If the user would rather do it all themselves, tell
them to run `claude-tele-connect setup` in their own terminal.)

## 1. Follow `status`

Run `claude-tele-connect status --json`. It lists each part (`you`, `voice`, `adb`, `phone`, `audio`) with
`done`, and `next` says the step to do now with the command (`next.do`). Do that step, run `status --json`
again, and repeat until `ready` is true. The steps:

**you**: ask the user for the name the AI should say it calls for, and optionally pronouns and the country
code for numbers saved without one (e.g. 91, 1). Then
`claude-tele-connect setup --owner "<name>" [--country-code 91] [--pronouns "she/her"]`.

**voice**: ask which AI voice they want, explaining briefly:
- `gemini` (default): **free** with a free key from https://aistudio.google.com/apikey (rate-limited;
  on the free tier Google may use what is said on calls to improve its products, which enabling billing on
  the key avoids). Users with a Google Cloud project can use Vertex instead: `--gcp-project <id>`.
- `openai`: OpenAI Realtime, paid per minute.
- `grok`: Grok Voice by xAI, paid. Runs through the Pipecat extra.
- `pipeline`: their choice of speech-to-text, LLM and voice, e.g. Deepgram + Claude + ElevenLabs
  (`--stt deepgram --llm anthropic:claude-haiku-4-5 --tts elevenlabs:<voice id>`). Slower to answer than the
  speech-to-speech options, so a fast LLM matters. Runs through the Pipecat extra.
- `local`: Whisper + Ollama + Kokoro on this computer: free and private, but slower. Needs Ollama
  (https://ollama.com) and `ollama pull llama3.2`.

Save it: `claude-tele-connect setup --provider <name> [--stt ... --llm ... --tts ...]`. For `grok`, `pipeline`
and `local`, `status` lists any missing Pipecat packages with the install command; run it (for a uv install:
`uv tool install --reinstall "claude-tele-connect[pipecat] @ git+https://github.com/CyberTron957/claude-tele-connect" --with "pipecat-ai[<extras>]"`,
or the `[grok]` / `[local]` extra). Pipecat needs Python 3.11+.

**keys**: run `claude-tele-connect key` (allow it up to 10 minutes). It opens a form in the user's browser,
served only on this computer, where they paste the keys the chosen voice needs. Tell them: "A page opened in
your browser: paste your <provider> key there and press Save." It prints only which keys were saved, never
the keys. If no browser opens (remote machine), give the user the printed `http://127.0.0.1:...` address.

Then confirm the voice works: `claude-tele-connect test-voice --json` (a short live test, no phone call; it
costs a fraction of a cent on paid providers). If `ok` is false, read `error` to the user (a wrong key is the
usual cause) and redo **keys**.

**adb**: install it: macOS `brew install android-platform-tools`; Debian/Ubuntu `sudo apt install adb` (ask
before sudo); Windows `winget install --id=Google.PlatformTools -e`. Otherwise point the user to
https://developer.android.com/tools/releases/platform-tools.

**phone**: the phone needs Android 13+ and a SIM that makes calls. Ask whether they want USB (most reliable,
simplest the first time) or Wi-Fi. Give the taps for that route only, as a short numbered list:
- Developer options (once): Settings → About phone → (Software information) → tap **Build number** 7 times,
  enter the PIN.
- USB: Settings → Developer options → **USB debugging** on; plug in; tap **Allow** (tick "Always allow").
  Then `claude-tele-connect phone status --json`. If `devices` shows `unauthorized`, they haven't tapped Allow yet.
- Wi-Fi (same network): Settings → Developer options → **Wireless debugging** on. Retry
  `claude-tele-connect phone status --json`. If discovery fails and the computer is under **Paired devices**,
  use the address at the top of the main Wireless debugging screen with
  `claude-tele-connect phone connect <ip:port> --json`. Only ask for a new pairing code if the computer is
  missing from **Paired devices**. In that case use **Pair device with pairing code** and run
  `claude-tele-connect phone pair <ip:port> <code> --json` with the address and code from that dialog.
  If several devices are online, ask which phone to use and run
  `claude-tele-connect phone select <device from adb devices> --json`.

**check**: `claude-tele-connect check --json`. It finds the phone's audio mode and saves it.
- `audio_mode: "phone"`: works over adb alone.
- `audio_mode: "bluetooth"`: the phone needs Bluetooth audio (Windows/Linux only). Help the user pair the phone
  with the computer in Bluetooth settings with **Calls** allowed. See
  [Bluetooth mode](https://github.com/CyberTron957/claude-tele-connect/blob/master/docs/usage.md#bluetooth-mode).
  Say this mode is new and has had little real-phone testing.
- `audio_mode: null` with a Bluetooth problem on macOS: say plainly this phone can't be used from a Mac.

## 2. First test call

Ask which number to use: one the user controls or an automated line, not a stranger. Then follow
`claude-tele-connect guide call` for a short test call (goal "Say hello, explain this is a test of an AI calling assistant, and say
goodbye", `--max-minutes 2`). That guide's rules apply: show the exact call and get a clear yes first.

Afterwards, tell them what the transcript shows and that setup is done. Mention that wireless debugging
turns itself off when the phone changes Wi-Fi or restarts; turning it back on is all that's needed
(`claude-tele-connect phone status` shows whether the phone is reachable).

## Reporting setup problems

If a problem remains after troubleshooting, offer to file an issue for the user. If the user or agent fixes
the project, offer to open a pull request. Get the user's approval before posting. Follow the
[contribution instructions for agents](https://github.com/CyberTron957/claude-tele-connect/blob/master/docs/ai.md#report-a-problem-or-contribute-a-fix).
