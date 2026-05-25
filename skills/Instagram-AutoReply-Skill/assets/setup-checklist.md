# Instagram AutoReply Setup Checklist

Work through this checklist before your bot goes live.

---

## Phase 1: Account & API Access

- [ ] Instagram account is Business or Creator type (not personal)
- [ ] Account is linked to a Facebook Page
- [ ] Facebook Developer account created at developers.facebook.com
- [ ] Facebook App created with "Business" type
- [ ] Instagram Graph API product added to the app
- [ ] Required permissions requested:
  - [ ] `instagram_basic`
  - [ ] `instagram_manage_comments`
  - [ ] `pages_read_engagement`
- [ ] Long-lived access token generated and stored securely
- [ ] Token expiry date noted (refresh required every 60 days)
- [ ] Token stored in environment variable (not hardcoded in code)

---

## Phase 2: Keyword & Reply Configuration

- [ ] All trigger keywords defined
- [ ] Each keyword has at least 2 reply variants
- [ ] Reply variants reviewed for tone, accuracy, and grammar
- [ ] Placeholders verified: `{username}` appears in replies
- [ ] Negative keyword list configured
- [ ] Rate limits set:
  - [ ] Max replies per day
  - [ ] Max replies per post
  - [ ] Max replies per user per day

---

## Phase 3: Technical Setup

- [ ] Webhook endpoint deployed (if using webhook approach)
- [ ] Webhook verified with Facebook (hub.challenge response working)
- [ ] Webhook subscribed to `comments` field on the Instagram object
- [ ] Dry-run mode enabled in config (`"dry_run": true`)
- [ ] Logging configured (output file or cloud logging)
- [ ] Deduplication store initialized (replied comment IDs)
- [ ] Token refresh script or reminder set up

---

## Phase 4: Testing

- [ ] Dry-run tested with at least 5 sample comments
- [ ] All keywords trigger the correct reply pool
- [ ] Randomization verified (different replies on repeated triggers)
- [ ] Negative keyword filter tested (negative comments are skipped)
- [ ] Rate limit logic tested (counter increments correctly)
- [ ] `{username}` placeholder replaced correctly in output
- [ ] Deduplication tested (same comment not replied to twice)

---

## Phase 5: Go Live

- [ ] Reply pool final-reviewed and approved
- [ ] Dry-run disabled (`"dry_run": false`)
- [ ] First live comment reply verified manually
- [ ] Log output confirmed working
- [ ] Monitoring set up (alert if bot stops running)
- [ ] Rollback plan ready (know how to disable the bot quickly)

---

## Ongoing Maintenance

- [ ] Refresh access token before 60-day expiry
- [ ] Review logs weekly for unexpected behavior
- [ ] Update reply variants periodically to keep content fresh
- [ ] Monitor Instagram API changelog for breaking changes
- [ ] Check reply volume against daily/monthly limits monthly
