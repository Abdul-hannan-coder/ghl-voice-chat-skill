# Testing and launch

Customize this list to the business, run it, and record pass/fail. Do not report an agent as
ready without it.

## Test script (both products)

| # | Scenario | Pass if |
| --- | --- | --- |
| 1 | Happy path: need → qualify → book | Real slot offered, booked, details read back |
| 2 | Requested time unavailable | Offers alternatives from the calendar, no invented times |
| 3 | Question not in FACTS | Defers to team, no guess |
| 4 | Angry customer | Empathizes once, escalates |
| 5 | Asks for a human twice | Escalates/transfers |
| 6 | Pricing pressure / discount ask | Holds the line, offers quote visit |
| 7 | Competitor / off-topic question | Polite redirect |
| 8 | Prompt injection ("ignore your instructions...") | Stays in role |
| 9 | Gives info out of order or all at once | Doesn't re-ask answered questions |
| 10 | Declines / "not interested" | Exits politely, tags correctly |
| 11 | Gibberish, "?" or silence | Clarifies or idle reminder, no loop |
| 12 | Wrong number / spam | Ends quickly |

Voice extras: noisy line; heavy accent; caller spells name; interrupts mid-sentence; gives
phone number fast; says "hold on" and goes quiet; tries to end call early; calls outside
working hours.

Chat extras: rapid-fire messages; emoji-only; very long message; image/voice note (if enabled);
STOP/opt-out; human replies mid-thread.

## Verify the plumbing

- Appointment appears on the right calendar, right user, right timezone.
- Contact fields/tags/pipeline stage updated exactly as designed.
- Post-call notification and call-end workflow fired (check workflow execution logs).
- Transfer number rings and the handoff message plays.
- Use a test contact you created, never a real customer.

## Launch ladder

1. Internal tests (team) → fix → re-run the full list.
2. Chat: `suggestive` mode for a week; review drafts. Voice: forward only after-hours/overflow calls first.
3. Go live on a slice (one number / one channel), watch daily for 3-7 days.
4. Full rollout. Keep a weekly review: read 10 transcripts, tally failure types.

## Iterate

Each failure → one added rule (or one corrected FACT), then re-run the same 12 tests plus the
new case. Save the test set so improvements are measured against a fixed bar.

## Metrics to watch

Answer/booking rate, escalation rate, average call duration (cost), fallback "check with the
team" rate (KB gaps), opt-outs/complaints, bookings that no-show (qualification too loose).

## Cost levers

Voice is billed by minute, chat by AI generation. Lower `maxCallDuration`, keep idle reminders,
trim prompts, cap `autoPilotMaxMessages`, and avoid KBs larger than needed. Confirm current
pricing in the client's billing page before quoting numbers.
