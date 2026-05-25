#!/usr/bin/env python3
"""
Generate a reply config JSON file for Instagram auto-comment replies.
Usage: python3 generate_reply_config.py
"""

import json
import os
import sys


def prompt(question: str, default: str = "") -> str:
    suffix = f" [{default}]" if default else ""
    answer = input(f"{question}{suffix}: ").strip()
    return answer if answer else default


def prompt_replies(keyword: str) -> list:
    print(f"\n  Enter reply variants for keyword '{keyword}'.")
    print("  (At least 2 required for randomization. Press Enter on an empty line to finish.)")
    replies = []
    i = 1
    while True:
        reply = input(f"  Reply {i}: ").strip()
        if not reply:
            if len(replies) < 2:
                print("  You need at least 2 replies. Please enter another.")
                continue
            break
        replies.append(reply)
        i += 1
    return replies


def build_config() -> dict:
    print("=== Instagram AutoReply Config Generator ===\n")

    account = prompt("Instagram username (without @)")
    match_mode = prompt("Default match mode (whole_word / contains)", default="whole_word")
    dry_run = prompt("Enable dry-run mode by default? (true/false)", default="true")
    max_per_day = prompt("Max auto-replies per day", default="150")
    max_per_post = prompt("Max auto-replies per post per day", default="30")
    max_per_user = prompt("Max replies per user per day", default="2")

    print("\nNow define your keyword triggers.")
    print("Enter each keyword when prompted. Press Enter on an empty keyword to finish.\n")

    keywords = []
    while True:
        kw = prompt("Keyword to trigger (e.g. PRICE, LINK, INFO) [leave empty to finish]")
        if not kw:
            if not keywords:
                print("You need at least one keyword.")
                continue
            break

        replies = prompt_replies(kw)

        keywords.append({
            "trigger": kw.lower(),
            "match_mode": match_mode,
            "case_sensitive": False,
            "replies": replies
        })
        print(f"  Added keyword '{kw}' with {len(replies)} reply variant(s).\n")

    negative_signals_raw = prompt(
        "\nNegative keywords to skip auto-reply (comma-separated)",
        default="scam,fake,fraud,terrible,worst,horrible,sue,report"
    )
    negative_signals = [s.strip() for s in negative_signals_raw.split(",") if s.strip()]

    config = {
        "account": account,
        "dry_run": dry_run.lower() == "true",
        "limits": {
            "max_replies_per_day": int(max_per_day),
            "max_replies_per_post": int(max_per_post),
            "max_replies_per_user_per_day": int(max_per_user),
            "min_delay_seconds": 2,
            "max_delay_seconds": 8
        },
        "negative_signals": negative_signals,
        "keywords": keywords
    }

    return config


def save_config(config: dict, output_path: str):
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(config, f, indent=2, ensure_ascii=False)
    print(f"\nConfig saved to: {output_path}")


def main():
    config = build_config()

    default_output = "reply_config.json"
    output_path = prompt(f"\nSave config to", default=default_output)

    save_config(config, output_path)

    print("\nNext steps:")
    print("1. Review the generated config file.")
    print("2. Set dry_run to false when ready to go live.")
    print("3. Pass this config to your Instagram bot script.")
    print("4. Run: python3 instagram_bot.py --config reply_config.json")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nCancelled.")
        sys.exit(0)
