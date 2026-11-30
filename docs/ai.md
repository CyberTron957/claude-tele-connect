# AI agent guide

## Install through an AI agent

Copy this prompt into Claude Code, Codex, Cursor or any coding agent that can run commands:

```
Install claude-tele-connect (https://github.com/CyberTron957/claude-tele-connect) so you can make phone
calls from my Android phone, and set it up for me.

1. If `claude-tele-connect --version` fails, install it: `uv tool install git+https://github.com/CyberTron957/claude-tele-connect`
   (or `pipx install git+...`; if neither exists, install uv first).
2. Run `claude-tele-connect guide setup` and follow it until `claude-tele-connect status` says ready.
   Tell me what I need to do on my phone. Never ask me to paste an API key in the chat; use the local key
   form the guide describes.
3. Then run `claude-tele-connect guide call` and follow it whenever I ask you to call someone.
```

The agent installs the tool and adb, picks the AI voice with you (Gemini has a free tier), and connects and
checks your phone. You only tap a few things on the phone (turn on USB or Wireless debugging), paste your API
key into a form that opens in your browser, and say yes to a test call. After that, just ask: *"call the
salon and move my haircut to Saturday"*. The agent places the call and tells you what
was agreed; it only asks first if something is unclear (several matching contacts, missing details).

In Claude Code you can instead add the plugin once and say **"set up phone calling"**:

```
/plugin marketplace add CyberTron957/claude-tele-connect
/plugin install tele-connect@claude-tele-connect
```

## Use it from an agent

`claude-tele-connect guide call` prints the rules an agent follows: look up the contact, call when your request is
specific (asking once only if something is unclear), then read the transcript and tell you the
outcome. In Claude Code the plugin's `call` skill does this for you (or copy `claude-plugin/skills/` into
`~/.claude/skills/`). Any other agent can run `claude-tele-connect call ... --yes --json` for the result and
transcript as JSON.

- [Detailed setup instructions for agents](../src/claude_tele_connect/guides/setup.md)
- [Detailed calling instructions for agents](../src/claude_tele_connect/guides/call.md)
- [Manual setup and CLI reference](usage.md)
