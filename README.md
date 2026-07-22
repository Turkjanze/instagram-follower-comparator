# Instagram Follower Comparator

A simple Python tool to compare your Instagram followers and following lists.  
It finds out:
- Who you follow but doesn't follow you back
- Who follows you but you don't follow back

## 🚀 Features

- Parses Instagram's `followers_1.json` and `following.json` files
- Recursively extracts all usernames from JSON structure
- Shows clear comparison results


## How to Download Your Instagram Data

- Go to Instagram → Settings → Privacy and Security
- Click "Download Data"
- Request download
- Wait for email with download link
- Extract and use the JSON files


## 📁 File Requirements

Place these files in the same folder as the script:
- `followers_1.json` (downloaded from Instagram)
- `following.json` (downloaded from Instagram)

## 🛠️ How to Use

```bash
python compare_followers.py