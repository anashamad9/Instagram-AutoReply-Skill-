# Keyword Matching Patterns

## Basic Case-Insensitive Match
```python
def matches_keyword(comment_text: str, keyword: str) -> bool:
    return keyword.lower() in comment_text.lower()
```
Use when: simple single-word triggers (PRICE, INFO, LINK).

## Whole-Word Match (avoids partial false positives)
```python
import re

def matches_whole_word(comment_text: str, keyword: str) -> bool:
    pattern = r'\b' + re.escape(keyword) + r'\b'
    return bool(re.search(pattern, comment_text, re.IGNORECASE))
```
Use when: "info" should not fire on "information".

## Multiple Keywords (any match)
```python
def matches_any_keyword(comment_text: str, keywords: list[str]) -> str | None:
    for kw in keywords:
        if matches_whole_word(comment_text, kw):
            return kw
    return None
```
Returns the first matched keyword or None.

## Keyword Config Structure
```json
{
  "keywords": [
    {
      "trigger": "price",
      "match_mode": "whole_word",
      "case_sensitive": false,
      "replies": [
        "Hey {username}! DM us for pricing details.",
        "Hi {username}, prices vary by package — slide into our DMs!",
        "Thanks for asking, {username}! Check our bio link for pricing."
      ]
    },
    {
      "trigger": "link",
      "match_mode": "whole_word",
      "case_sensitive": false,
      "replies": [
        "The link is in our bio, {username}!",
        "Check the link in bio, {username} — it's all there!"
      ]
    }
  ]
}
```

## Negative Keywords (skip auto-reply)
Comments containing negative signals should be excluded from auto-reply and flagged for manual review:
```python
NEGATIVE_SIGNALS = ["scam", "fake", "report", "hate", "worst", "terrible"]

def is_negative_comment(comment_text: str) -> bool:
    text = comment_text.lower()
    return any(word in text for word in NEGATIVE_SIGNALS)
```

## Deduplication (don't reply twice to same comment)
```python
replied_comment_ids = set()

def should_reply(comment_id: str) -> bool:
    if comment_id in replied_comment_ids:
        return False
    replied_comment_ids.add(comment_id)
    return True
```
Persist this set to a file or database between runs.

## Priority Order
When multiple keywords match the same comment, use the first keyword in config order:
```python
def find_first_match(comment_text: str, config: dict) -> dict | None:
    for kw_config in config['keywords']:
        if matches_whole_word(comment_text, kw_config['trigger']):
            return kw_config
    return None
```

## Placeholder Substitution
```python
def apply_placeholders(reply: str, username: str, keyword: str) -> str:
    return reply.replace('{username}', f'@{username}') \
                .replace('{keyword}', keyword)
```
