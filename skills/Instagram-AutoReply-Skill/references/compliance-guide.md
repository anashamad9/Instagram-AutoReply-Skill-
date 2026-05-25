# Instagram Compliance & Account Safety Guide

## Instagram Platform Policy

Instagram's Platform Policy (Meta's Terms of Service) prohibits:
- Automated or bulk comment activity that violates the spirit of authentic engagement
- Using automation to create the impression of organic user activity
- Sending unsolicited commercial messages at scale
- Using third-party apps that access Instagram data without authorization

## What Is Allowed

- Automated replies triggered by explicit user actions (a user comments first)
- Using the official Instagram Graph API with a properly authorized Business/Creator account
- Keyword-based reply automation is used by many legitimate businesses (ManyChat, etc.)
- The key distinction: the user initiated the interaction — you are replying, not cold-messaging

## Account Safety Rules

1. **Use only official API** — do not use unofficial APIs, scrapers, or browser bots. These violate ToS and risk permanent ban.

2. **Only run on Business/Creator accounts** — personal accounts lack the API access needed and are at higher risk of action if unofficial tools are used.

3. **Keep automation transparent** — replies should sound like they could come from a real person. Do not impersonate a human if asked directly.

4. **Volume matters** — low-to-medium volume (under 100 auto-replies/day) is far less likely to trigger spam detection than high-volume campaigns.

5. **No spam content** — replies must provide genuine value (answering questions, directing to resources). Do not use auto-replies to push unsolicited promotions.

6. **Respect opt-out signals** — if a user replies with "stop" or "unsubscribe", flag for manual review and do not auto-reply further to that user.

## Meta App Review

If your Facebook app is used only for your own account (developer use, no third-party users), you do not need to go through App Review. If you build a tool that accesses other people's Instagram accounts, you must complete Meta App Review and request advanced permissions.

## Data Handling

- Do not store comment text or usernames longer than needed for the reply workflow.
- Do not sell or share user data from Instagram comments.
- Follow GDPR / CCPA if operating in relevant regions.

## Risks & Mitigations

| Risk                            | Mitigation                                        |
|---------------------------------|---------------------------------------------------|
| Account action (warning/ban)    | Stay within rate limits, use official API only    |
| Spam flag from users            | Keep reply volume low, replies genuinely helpful  |
| Token expiry stops automation   | Automate token refresh, set expiry alerts         |
| Negative PR (robotic replies)   | Use humanized templates, test before going live   |
| Replying to sensitive comments  | Implement negative keyword filter                 |

## Recommended Before Going Live Checklist

- [ ] Reviewed all reply templates for tone and accuracy
- [ ] Dry-run tested on at least 10 sample comments
- [ ] Negative keyword filter enabled
- [ ] Daily and per-post reply caps configured
- [ ] Logging enabled
- [ ] Token refresh automation in place
- [ ] Access scoped to minimum required permissions
