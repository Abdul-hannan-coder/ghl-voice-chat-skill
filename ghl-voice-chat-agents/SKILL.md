---
name: ghl-voice-chat-agents
description: Build GoHighLevel (HighLevel / LeadConnector) Voice AI agents and Conversation AI chatbots end to end - discovery, production-grade prompts, greeting, knowledge base, actions/booking, API creation, workflows, testing and launch. Use whenever the user wants to create, write a prompt for, configure, debug or improve a GHL voice agent, AI receptionist, phone bot, SMS/WebChat/WhatsApp/IG/FB chatbot, Conversation AI bot, or Agent Studio agent.
---

# GHL Voice AI + Conversation AI builder

Two products, one method. **Voice AI** = phone calls (inbound/outbound). **Conversation AI** =
text chatbot (SMS, WebChat, WhatsApp, IG, FB, Email). Both are a prompt + facts + actions +
guardrails, tested against nasty inputs before going live.

This skill is self-contained. It needs no project, no other skill, no stored client data.

## Workflow

1. **Discover** — fill the brief below (ask only for what you can't infer).
2. **Pick the product** — see table.
3. **Write the prompt** — `references/voice-prompt.md` or `references/chatbot-prompt.md`.
   Output it in a code block, ready to paste. Real values from the brief, never `{{placeholders}}`
   unless they are real GHL custom values (e.g. `{{contact.first_name}}`).
4. **Create it** — by UI click-path (default) or API (`references/api.md`) if the user has a token.
5. **Wire actions & follow-up** — `references/actions-workflows.md`.
6. **Test, then launch** — `references/testing-launch.md`. Do not skip; never call it done untested.

## Brief (the minimum to build a good agent)

| Item | Example |
| --- | --- |
| Business, industry, location, timezone | "Smith Plumbing, Austin, America/Chicago" |
| Channel(s) | Inbound calls / outbound calls / SMS + WebChat |
| Job (ONE primary) | Qualify + book a quote visit |
| Facts it may state | hours, services, price ranges, service area, policies |
| Qualification questions | in order, with must-have vs nice-to-have |
| Booking | which calendar, duration, who gets assigned |
| Escalation | when to hand to human, number/user to transfer to |
| Tone / persona | warm, brisk, formal; agent name |
| Hard no's | no pricing quotes, no medical/legal advice, no promises |
| After the interaction | tags, pipeline stage, notification, workflow |

If the user gives an existing prompt/transcript, diagnose it against the rules below first
rather than rewriting from scratch.

## Choosing the product

| Need | Use |
| --- | --- |
| Answer/make phone calls, book by voice | **Voice AI** agent |
| Reply on SMS/WebChat/IG/FB/WhatsApp/Email | **Conversation AI** bot |
| Both, same business | Build both; share the same fact sheet so they never contradict |
| Voice agent that texts a booking link after | Voice AI + call-end Workflow (SMS) |
| Complex multi-step / tool-heavy logic | Agent Studio or n8n via a webhook action |

Conversation AI modes: `off` (silent), `suggestive` (drafts for a human to send),
`auto-pilot` (replies on its own). Start new clients on `suggestive`, move to `auto-pilot`
after reviewing real drafts.

## Rules that apply to every agent

1. **One job.** An agent that does everything does nothing well. Secondary tasks → escalate.
2. **Facts are injected, not remembered.** Put a FACTS block in the prompt. The rule is
   "state only facts from FACTS; otherwise say you'll check with the team."
3. **Booking is a tool call.** Never state a time as available unless the calendar action returned it.
4. **Positive instructions** ("do X") beat negative ("don't Y"). Keep the hard no's as a short list.
5. **Every failure becomes one added rule**, not a rewrite.
6. **Escalation is mandatory:** angry caller, refund/legal/medical, asks for a human twice,
   anything outside FACTS twice in a row.
7. **Compliance:** outbound calls/SMS need consent, DND respected, recording disclosure where
   required, opt-out honored ("STOP"). Flag this to the user for outbound builds.
8. **Verify before claiming.** GHL's UI and API change often. If unsure of a field, endpoint or
   setting, fetch the current docs (`https://marketplace.gohighlevel.com/docs/ghl/<area>/<page>.md`)
   or say you're unsure. Never invent an endpoint or a UI option.
9. **Secrets:** never ask the user to paste a token into chat. Use env vars
   (`GHL_TOKEN`, `GHL_LOCATION_ID`) and `scripts/ghl.py`. Never write a token to a file or prompt.

## Deliverable format

Give the user, in this order: (1) the final prompt(s), (2) greeting/welcome message,
(3) settings table (voice, language, patience, max duration, mode, channels, hours),
(4) actions + workflow list, (5) the test script from `testing-launch.md` customized to this
business. Lead with the answer; no preamble.
