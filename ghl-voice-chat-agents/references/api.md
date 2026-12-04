# GHL Voice AI + Conversation AI API

Base: `https://services.leadconnectorhq.com`
Verified against marketplace.gohighlevel.com docs on 2026-12-04. **These APIs move fast;
re-check the page before relying on a field:**
`https://marketplace.gohighlevel.com/docs/ghl/voice-ai/create-agent.md`
`https://marketplace.gohighlevel.com/docs/ghl/conversation-ai/create-agent.md`

Headers: `Authorization: Bearer <Private Integration token>`, `Content-Type: application/json`,
and **`Version: v3`** (not the usual `2021-07-28` — this is a real quirk of these two APIs).

Token: sub-account *Settings → Private Integrations*. Scopes: `voice-ai-agents.write`
(Voice AI), `conversation-ai.write` (Conversation AI). Add read scopes as needed.
A 403 with a valid token = missing scope.

## Voice AI — `POST /voice-ai/agents` (201)

Only `locationId` is required. Everything else has a default.

| Field | Notes |
| --- | --- |
| `locationId` | required |
| `agentName` | 1-40 chars |
| `businessName` | defaults to location name |
| `welcomeMessage` | 1-190 chars |
| `agentPrompt` | the full voice prompt |
| `voiceId` | auto if omitted |
| `language` | `en-US` `pt-BR` `es` `fr` `de` `it` `nl-NL` `multi` |
| `patienceLevel` | `low` `medium` `high` (default high) |
| `maxCallDuration` | 180-900 s (default 300) |
| `sendUserIdleReminders` / `reminderAfterIdleTimeSeconds` | bool / 1-20 (default 8) |
| `inboundNumber`, `numberPoolId` | attach a phone number or pool |
| `callEndWorkflowIds` | up to 10 workflow IDs fired after the call |
| `sendPostCallNotificationTo` | object; if sent, ALL of `admins`, `allUsers`, `contactAssignedUser`, `specificUsers[]`, `customEmails[]` are required |
| `agentWorkingHours` | `[{dayOfTheWeek: 1-7 (Mon=1), intervals:[{startHour,endHour,startMinute,endMinute}]}]`; empty = 24/7 |
| `timezone` | IANA, e.g. `America/Chicago` |
| `isAgentAsBackupDisabled` | bool |
| `translation` | `{enabled, language}`; enabled only if agent language isn't `en-US`; language must be agent language or `en-US` |

Example:

```json
{
  "locationId": "<from env>",
  "agentName": "Sam",
  "businessName": "Smith Plumbing",
  "welcomeMessage": "Hi, thanks for calling Smith Plumbing, this is Sam, the virtual assistant. How can I help?",
  "agentPrompt": "<prompt from voice-prompt.md>",
  "language": "en-US",
  "patienceLevel": "medium",
  "maxCallDuration": 420,
  "timezone": "America/Chicago",
  "agentWorkingHours": [{"dayOfTheWeek": 1, "intervals": [{"startHour": 8, "startMinute": 0, "endHour": 17, "endMinute": 0}]}],
  "sendPostCallNotificationTo": {"admins": true, "allUsers": false, "contactAssignedUser": true, "specificUsers": [], "customEmails": []}
}
```

Not confirmed from the create page: update/get/list/delete routes, call-log endpoints and
in-call action configuration. Check the Voice AI section of the docs index before using them;
actions (calendar booking, transfer, custom webhooks) are normally configured in the UI.

## Conversation AI — `POST /conversation-ai/agents` (201)

Verify the exact path on the docs page above. Scope `conversation-ai.write`.

Required: `name`, `personality`, `goal`, `instructions`.
Optional: `businessName`, `mode` (`off|suggestive|auto-pilot`, default off), `channels`
(`IG FB SMS WebChat WhatsApp Live_Chat Email`), `isPrimary`, `waitTime` (default 2),
`waitTimeUnit` (`seconds|minutes`), `sleepOnManualMessage`, `sleepOnWorkflowMessage`,
`sleepTime`/`sleepTimeUnit` (if `sleepEnabled`, deprecated), `fullPrompt` (overrides the three
text fields when non-empty), `autoPilotMaxMessages` (1-100, default 75), `knowledgeBaseIds`,
`respondToImages`, `respondToAudio`.

## Using the helper

```bash
export GHL_TOKEN=...   GHL_LOCATION_ID=...        # set in your own shell, never in chat
python3 scripts/ghl.py voice-create agent.json     # JSON body; locationId auto-filled
python3 scripts/ghl.py convai-create bot.json
python3 scripts/ghl.py raw GET /calendars/ --version 2021-04-15
python3 scripts/ghl.py --dry-run voice-create agent.json
```

Always `--dry-run` first and show the user the body before a real create. Creation is a
write to the client's live account: name the location, get an explicit yes.

## Related API surfaces used when wiring agents (Version `2021-07-28` unless noted)

- Calendars `GET /calendars/` and `/calendars/{id}/free-slots` use `2021-04-15`; free-slot dates are epoch **ms**.
- Contacts `POST /contacts/upsert`, tags `POST /contacts/{id}/tags` (additive; can fire workflows).
- Custom fields `GET /locations/{locationId}/customFields` (ID-keyed).
- Conversations/messages use `2021-04-15`. Phone numbers must be E.164. DND silently suppresses sends.
- Rate limit: 100 req / 10 s, 200k / day per location per app. 429 = back off.
