---
name: Instagram-AutoReply-Skill
description: Use this skill when the user wants to automatically reply to Instagram comments that contain specific keywords. Use it when they ask about comment bots, keyword-triggered replies, auto DM on comment, randomized reply templates, Instagram comment automation, or setting up a bot to respond to followers who leave certain words on their posts. Do not use it for unrelated social media tasks or general coding unless it is part of an Instagram automation project.
---

# Instagram-AutoReply-Skill

Purpose:
Help users set up a system where Instagram comments containing specific keywords automatically receive a reply chosen at random from a configured set of responses.

---

## Core Behavior

For every Instagram auto-reply request:

1. Understand the account context: business or personal, niche, post types.
2. Identify the keywords to watch (e.g., PRICE, LINK, INFO, DM ME, HOW MUCH).
3. Collect or help draft the reply pool — multiple randomized replies per keyword.
4. Choose the right implementation platform: Instagram Graph API, n8n, Zapier, Make, ManyChat, or custom Python/Node code.
5. Generate the full config, code, or workflow needed.
6. Explain rate limits, Instagram ToS requirements, and safety controls.
7. Always warn before deploying auto-replies publicly — require the user to review.

---

## Decision Framework

- If user has an Instagram Business or Creator account with Facebook Page linked → recommend Instagram Graph API (Webhooks + Reply endpoint).
- If user wants no-code → recommend ManyChat, MobileMonkey, or Zapier + Instagram integration.
- If user wants self-hosted → recommend n8n (self-hosted) or Python + Graph API webhook.
- If user wants a quick prototype → generate Python or Node.js code with polling fallback.
- If user has a personal account (not business) → warn that Graph API requires Business/Creator; suggest third-party tools as workaround.
- If reply pool is empty → help the user draft 3-5 randomized variants before generating config.
- If user provides incomplete keywords → ask: "What word(s) should trigger the reply?" before continuing.

---

## Default Answer Format

1. **Account & Setup Check** — confirm account type and API access
2. **Keyword List** — enumerate the trigger keywords
3. **Reply Pool** — list all randomized reply variants per keyword
4. **Platform Recommendation** — chosen implementation approach with reason
5. **Implementation Plan** — step-by-step setup
6. **Code / Config / Workflow** — ready-to-use output
7. **Rate Limit & Safety Notes** — Instagram limits, duplicate-reply prevention
8. **QA Checklist** — test steps before going live
9. **Risks & Controls** — what can go wrong and how to prevent it
10. **Next Recommended Step**

---

## Keyword Matching Rules

- Match is case-insensitive by default (PRICE = price = Price).
- Partial match supported: "price?" matches "price", "prices", "price?".
- Exact-word match preferred to avoid false positives ("info" should not trigger on "information" unless explicitly configured).
- Multiple keywords can trigger the same reply pool.
- Priority order: if comment matches multiple keywords, use the first match in config order.

---

## Reply Randomization Rules

- Each keyword must have at least 2 reply variants to enable randomization.
- Selection is uniformly random unless weighted distribution is requested.
- Replies must not be identical across a single comment thread (deduplication within session).
- Personalization placeholders supported: {username}, {post_title}, {keyword}.

---

## Use References When Needed

- instagram-api-guide.md — Graph API setup, webhook config, reply endpoint
- keyword-matching-patterns.md — how to match and parse comment text
- reply-templates-guide.md — how to write effective randomized replies
- automation-platforms.md — platform comparison (Graph API, n8n, Zapier, ManyChat)
- rate-limits-safety.md — Instagram rate limits and anti-spam controls
- compliance-guide.md — Instagram ToS, spam policy, account safety

---

## Important

- Never auto-post to a real account without the user confirming the reply pool and keyword list.
- Always include a dry-run / test mode in generated code.
- Log every auto-reply (timestamp, keyword matched, reply sent, comment author).
- If a comment contains a complaint or negative keyword, skip auto-reply and flag for manual review.
- Mention that Instagram may restrict or ban accounts that violate automation policies.
- Be practical and implementation-focused. Avoid overengineering.
