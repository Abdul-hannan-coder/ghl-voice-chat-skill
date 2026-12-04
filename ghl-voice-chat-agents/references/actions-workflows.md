# Actions, knowledge base, workflows

Menu labels shift between GHL releases. Describe the capability, give the click-path as
"Settings / AI Agents → ...", and tell the user to confirm names in their UI.

## Actions an agent typically needs

| Capability | Purpose | Prompt must say |
| --- | --- | --- |
| Calendar booking / availability | Offer real slots, book | "Use the calendar action; never invent times" |
| Call transfer (voice) | Hand to human mid-call | When to transfer + what to say first |
| Update contact field | Save answers (service needed, budget, address) | Which fields to fill after each answer |
| Send SMS/email | Link, confirmation, address | "Send the booking link by text" (don't read URLs aloud) |
| Custom webhook / API call | Look up order, CRM, n8n | Describe WHEN to call it and what it returns |
| Add tag / trigger workflow | Route the lead | Tag names must match exactly |

Tool/action descriptions are prompts. Include when to use and when not to:
`book_appointment — Books the slot. Use only after the caller confirmed a specific time returned by check_availability.`

## Knowledge base

- Curate: FAQs, service pages, policies. Not whole websites.
- Keep prices/hours in the prompt FACTS (authoritative) and the KB for long-tail questions.
- Re-crawl or re-upload when the business changes; stale KB is the top cause of wrong answers.

## Post-interaction workflows

**Voice (call-end workflow, up to 10 via `callEndWorkflowIds`)**
1. If booked: tag `ai-booked`, move opportunity to "Booked", send confirmation SMS/email.
2. If not booked: tag `ai-no-booking`, create a follow-up task or SMS ("Sorry we missed booking, here's the link").
3. If escalated/angry: notify the owner immediately (internal notification + task).
4. Always: store call summary/transcript on the contact (note or custom field).

**Chat**
- Inbound message trigger → bot replies; "customer replied" re-engagement after 24 h of silence.
- Human takeover: enable sleep on manual/workflow messages so bot and human don't double up.

**Outbound voice**
- Trigger on form submit / tag. Add wait + business-hours gate + DND check. Retry cap (e.g. 3
  attempts over 2 days). Consent record required. Stop on answer, booking, or opt-out.

## Pipeline hygiene

Define tags and stages BEFORE building: `ai-booked`, `ai-no-booking`, `needs-human`,
`opted-out`. Use exact strings in prompts, workflows and reports. Pull real IDs from the
account instead of guessing.
