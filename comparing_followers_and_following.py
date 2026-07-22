"""
Instagram Followers vs. Following Comparison Tool

Compares your Instagram followers with the people you follow.
Identifies who doesn't follow you back and who you don't follow back.

USAGE:
1. Place followers_1.json and following.json in the same folder as this script.
2. Run: python compare_followers.py
"""

import json
import os

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
FOLLOWERS_FILE = os.path.join(SCRIPT_DIR, "followers_1.json")
FOLLOWING_FILE = os.path.join(SCRIPT_DIR, "following.json")


def extract_username_from_href(href):
    """Extract username from Instagram href, e.g. https://www.instagram.com/_u/gabe_hanjis -> gabe_hanjis"""
    return href.rstrip("/").split("/")[-1]


def load_usernames(file_path):
    """Recursively extract all usernames from Instagram JSON file (via 'href' keys)."""
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")

    with open(file_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    usernames = set()

    def recursive_search(node):
        if isinstance(node, dict):
            for key, value in node.items():
                if key == "href" and isinstance(value, str):
                    usernames.add(extract_username_from_href(value))
                else:
                    recursive_search(value)
        elif isinstance(node, list):
            for item in node:
                recursive_search(item)

    recursive_search(data)
    return usernames


def main():
    followers = load_usernames(FOLLOWERS_FILE)
    following = load_usernames(FOLLOWING_FILE)

    if len(followers) == 0 or len(following) == 0:
        print("ERROR: Parsing failed.")
        print(f"  Followers found: {len(followers)}")
        print(f"  Following found: {len(following)}")
        return

    not_following_back = following - followers   # You follow them, they don't follow you back
    fans = followers - following                 # They follow you, you don't follow them back

    print(f"Total followers (follow you): {len(followers)}")
    print(f"Total following (you follow): {len(following)}")

    print(f"\nYOU FOLLOW THEM, THEY DON'T FOLLOW YOU BACK ({len(not_following_back)}):")
    for username in sorted(not_following_back, key=str.lower):
        print(f"  - {username}")

    print(f"\nTHEY FOLLOW YOU, YOU DON'T FOLLOW THEM BACK ({len(fans)}):")
    for username in sorted(fans, key=str.lower):
        print(f"  - {username}")


if __name__ == "__main__":
    main()