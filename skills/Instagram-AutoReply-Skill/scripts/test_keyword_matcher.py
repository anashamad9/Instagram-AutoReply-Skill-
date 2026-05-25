#!/usr/bin/env python3
"""
Test keyword matching logic against sample comments.
Usage: python3 test_keyword_matcher.py [--config reply_config.json]
"""

import json
import os
import random
import re
import sys


def load_config(path: str) -> dict:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def matches_whole_word(comment_text: str, keyword: str) -> bool:
    pattern = r'\b' + re.escape(keyword) + r'\b'
    return bool(re.search(pattern, comment_text, re.IGNORECASE))


def matches_contains(comment_text: str, keyword: str) -> bool:
    return keyword.lower() in comment_text.lower()


def find_first_match(comment_text: str, keywords_config: list) -> dict | None:
    for kw in keywords_config:
        mode = kw.get("match_mode", "whole_word")
        trigger = kw["trigger"]
        if mode == "whole_word":
            matched = matches_whole_word(comment_text, trigger)
        else:
            matched = matches_contains(comment_text, trigger)
        if matched:
            return kw
    return None


def is_negative(comment_text: str, negative_signals: list) -> bool:
    text = comment_text.lower()
    return any(word in text for word in negative_signals)


def select_reply(kw_config: dict, username: str = "user") -> str:
    reply = random.choice(kw_config["replies"])
    return reply.replace("{username}", f"@{username}") \
                .replace("{keyword}", kw_config["trigger"])


def run_tests(config: dict):
    keywords = config.get("keywords", [])
    negative_signals = config.get("negative_signals", [])

    sample_comments = []

    for kw in keywords:
        sample_comments.append({
            "text": f"Hey what is the {kw['trigger']}?",
            "username": "testuser1",
            "expected_keyword": kw["trigger"]
        })
        sample_comments.append({
            "text": kw["trigger"].upper(),
            "username": "testuser2",
            "expected_keyword": kw["trigger"]
        })

    sample_comments.append({
        "text": "This looks like a scam!",
        "username": "testuser3",
        "expected_keyword": None,
        "expect_negative": True
    })
    sample_comments.append({
        "text": "Great post! Love it",
        "username": "testuser4",
        "expected_keyword": None
    })

    print(f"Running {len(sample_comments)} test comment(s)...\n")

    passed = 0
    failed = 0

    for i, comment in enumerate(sample_comments, 1):
        text = comment["text"]
        username = comment["username"]
        expected_kw = comment.get("expected_keyword")
        expect_negative = comment.get("expect_negative", False)

        negative = is_negative(text, negative_signals)
        match = find_first_match(text, keywords) if not negative else None

        actual_kw = match["trigger"] if match else None
        reply = select_reply(match, username) if match else None

        status = "PASS"
        notes = []

        if expect_negative and not negative:
            status = "FAIL"
            notes.append("expected negative flag but comment was not flagged")
        elif not expect_negative and negative:
            status = "FAIL"
            notes.append("comment was incorrectly flagged as negative")
        elif actual_kw != expected_kw:
            status = "FAIL"
            notes.append(f"expected keyword '{expected_kw}' but got '{actual_kw}'")

        marker = "[PASS]" if status == "PASS" else "[FAIL]"
        print(f"  {marker} Test {i}: \"{text}\"")
        if negative:
            print(f"         -> Flagged as negative comment (skipped)")
        elif reply:
            print(f"         -> Keyword: '{actual_kw}' | Reply: {reply}")
        else:
            print(f"         -> No keyword matched (no reply sent)")
        if notes:
            for note in notes:
                print(f"         !! {note}")
        print()

        if status == "PASS":
            passed += 1
        else:
            failed += 1

    print(f"Results: {passed} passed, {failed} failed out of {len(sample_comments)} tests.")
    return failed == 0


def main():
    config_path = "reply_config.json"
    if len(sys.argv) > 1 and sys.argv[1] == "--config" and len(sys.argv) > 2:
        config_path = sys.argv[2]

    if not os.path.exists(config_path):
        print(f"Config file not found: {config_path}")
        print("Run generate_reply_config.py first to create a config.")
        sys.exit(1)

    config = load_config(config_path)
    print(f"Loaded config for account: @{config.get('account', 'unknown')}\n")

    success = run_tests(config)
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
