#!/usr/bin/env python3
"""Post a JSON draft (from the Claude Project) plus one image to a Facebook Page.

Usage:
  python tools/post_to_facebook.py posts/example.json --image path/or/https-url.jpg [--publish]

Without --publish it only prints what it would send (dry run).
Reads FB_PAGE_ID, FB_PAGE_ACCESS_TOKEN, FB_GRAPH_VERSION from the environment or .env.
"""
import argparse
import json
import mimetypes
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
import uuid
from pathlib import Path


def load_env(path=".env"):
    if not Path(path).exists():
        return
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            key, value = line.split("=", 1)
            os.environ.setdefault(key.strip(), value.strip())


def multipart(fields, file_field, file_path):
    boundary = uuid.uuid4().hex
    body = b""
    for name, value in fields.items():
        body += f'--{boundary}\r\nContent-Disposition: form-data; name="{name}"\r\n\r\n{value}\r\n'.encode()
    mime = mimetypes.guess_type(file_path)[0] or "application/octet-stream"
    body += (
        f'--{boundary}\r\nContent-Disposition: form-data; name="{file_field}"; '
        f'filename="{Path(file_path).name}"\r\nContent-Type: {mime}\r\n\r\n'
    ).encode()
    body += Path(file_path).read_bytes() + f"\r\n--{boundary}--\r\n".encode()
    return body, f"multipart/form-data; boundary={boundary}"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("draft", help="JSON file with at least a 'message' field")
    parser.add_argument("--image", required=True, help="local image path or public https URL")
    parser.add_argument("--publish", action="store_true", help="actually post (default: dry run)")
    args = parser.parse_args()

    load_env()
    draft = json.loads(Path(args.draft).read_text(encoding="utf-8"))
    message = draft.get("message", "").strip()
    if not message:
        sys.exit("draft has no 'message'")
    if draft.get("needs_fact_check"):
        sys.exit(f"draft still needs fact check: {draft['needs_fact_check']}")

    is_url = args.image.startswith(("http://", "https://"))
    if not is_url and not Path(args.image).is_file():
        sys.exit(f"image not found: {args.image}")

    page_id = os.environ.get("FB_PAGE_ID", "")
    token = os.environ.get("FB_PAGE_ACCESS_TOKEN", "")
    version = os.environ.get("FB_GRAPH_VERSION", "v26.0")
    endpoint = f"https://graph.facebook.com/{version}/{page_id or '<PAGE_ID>'}/photos"

    print(f"POST {endpoint}\nimage: {args.image}\n--- message ---\n{message}\n---------------")
    if not args.publish:
        print("dry run: add --publish to post")
        return
    if not page_id or not token:
        sys.exit("set FB_PAGE_ID and FB_PAGE_ACCESS_TOKEN in .env")

    fields = {"message": message, "access_token": token}
    if is_url:
        fields["url"] = args.image
        data, ctype = urllib.parse.urlencode(fields).encode(), "application/x-www-form-urlencoded"
    else:
        data, ctype = multipart(fields, "source", args.image)

    req = urllib.request.Request(endpoint, data=data, headers={"Content-Type": ctype})
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            print("posted:", resp.read().decode())
    except urllib.error.HTTPError as err:
        sys.exit(f"Facebook error {err.code}: {err.read().decode()}")


if __name__ == "__main__":
    main()
