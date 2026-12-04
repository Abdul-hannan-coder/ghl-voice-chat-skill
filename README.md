# ghl-voice-chat-agents

A reusable Claude Code skill for building GoHighLevel **Voice AI agents** and **Conversation AI chatbots**:
discovery brief, production prompts, settings, actions/workflows, API creation, test script and launch plan.

## Install

```bash
git clone https://github.com/Abdul-hannan-coder/ghl-voice-chat-skill.git
cp -r ghl-voice-chat-skill/ghl-voice-chat-agents ~/.claude/skills/
```

Then ask Claude: "build a GHL voice agent for a plumbing company" (it triggers automatically).

## Optional API creation

```bash
export GHL_TOKEN=...  GHL_LOCATION_ID=...   # Private Integration token; scopes voice-ai-agents.write, conversation-ai.write
python3 ~/.claude/skills/ghl-voice-chat-agents/scripts/ghl.py --dry-run voice-create agent.json
```

Contains no client data or credentials.
