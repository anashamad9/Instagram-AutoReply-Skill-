# Rate Limits & Safety Controls

## Instagram Graph API Rate Limits

| Limit Type                | Value                              |
|---------------------------|------------------------------------|
| API calls per hour        | ~200 per access token              |
| Comment replies per post  | Not officially published           |
| Comments per hour (bot)   | ~60 recommended max (conservative) |
| Webhook delivery          | Near real-time                     |
| Token expiry              | Long-lived: 60 days                |

## Practical Safety Rules

### 1) Reply Throttle
Never reply faster than 1 reply per 2 seconds. Add a minimum delay between API calls:
```python
import time
time.sleep(2)  # minimum 2 seconds between replies
```

### 2) Daily Reply Cap
Hard-cap the number of auto-replies per day to avoid triggering Instagram's spam detection:
```python
MAX_REPLIES_PER_DAY = 150

replies_today = 0

def can_reply() -> bool:
    return replies_today < MAX_REPLIES_PER_DAY
```
Reset the counter at midnight.

### 3) Per-Post Reply Cap
Limit replies per post per day to prevent flood patterns on viral posts:
```python
MAX_REPLIES_PER_POST = 30
```

### 4) Per-User Reply Cap
Never reply to the same user more than once per post, and limit per day:
```python
MAX_REPLIES_PER_USER_PER_DAY = 2
```
This prevents the appearance of harassment or spam toward a single user.

### 5) Deduplication
Always track replied comment IDs to avoid replying twice:
```python
# Store in a file or database, not just memory
replied_ids = load_replied_ids()

def record_reply(comment_id: str):
    replied_ids.add(comment_id)
    save_replied_ids(replied_ids)
```

### 6) Negative Keyword Filter
Skip auto-reply and flag for manual review if the comment contains:
- Complaint words: scam, fake, fraud, terrible, worst, horrible
- Legal words: sue, report, lawyer
- Offensive content (configure a profanity list)

### 7) Reply Queue with Jitter
Add random delay (jitter) to avoid deterministic timing patterns:
```python
import random
delay = random.uniform(2.0, 8.0)
time.sleep(delay)
```

### 8) Logging
Log every action with full context:
```json
{
  "timestamp": "2026-05-26T10:15:00Z",
  "post_id": "17854321",
  "comment_id": "17891234",
  "commenter": "username123",
  "comment_text": "what's the price?",
  "keyword_matched": "price",
  "reply_sent": "Hey @username123! DM us for pricing details.",
  "status": "sent"
}
```

### 9) Dry-Run Mode
Always implement a dry-run flag that logs what would be sent without actually posting:
```python
DRY_RUN = True  # set to False to go live

if not DRY_RUN:
    post_reply(comment_id, reply_text, token)
else:
    print(f"[DRY RUN] Would reply to {comment_id}: {reply_text}")
```

### 10) Error Handling
Handle API errors gracefully:
- 429 Too Many Requests → back off exponentially, wait 15 minutes
- 400 Bad Request → log and skip, do not retry
- 401 Unauthorized → token expired, trigger token refresh
- 500 Server Error → retry once after 30 seconds, then skip
