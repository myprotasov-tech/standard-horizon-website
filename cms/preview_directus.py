#!/usr/bin/env python3
"""Read-only Directus catalog comparison and safe local preview export.

This is NOT a publisher. It never writes to the website, GitHub or the CMS.
It uses the private server .env and communicates with Directus only on loopback.
"""
import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
API = "http://127.0.0.1:8055"
MODEL_FIELDS = "id,model,slug,category,description,image_path,detail_page,status,sort,main_image"
IMAGE = re.compile(r"\.\./assets/products/[a-zA-Z0-9._-]+\.(?:png|jpg|jpeg|webp)")
DETAIL = re.compile(r"\.\./products/[a-zA-Z0-9._-]+\.html")
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")


def api_request(method, path, body=None, token=None):
    data = None if body is None else json.dumps(body).encode("utf-8")
    headers = {"Accept": "application/json"}
    if data is not None:
        headers["Content-Type"] = "application/json"
    if token:
        headers["Authorization"] = "Bearer " + token
    req = urllib.request.Request(API + path, headers=headers, data=data, method=method)
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    try:
        with opener.open(req, timeout=20) as res:
            return json.loads(res.read().decode("utf-8"))["data"]
    except urllib.error.HTTPError as error:
        raise RuntimeError(f"Directus {method} {path.split('?')[0]}: HTTP {error.code}") from None
    except urllib.error.URLError:
        raise RuntimeError("Local Directus API unavailable") from None


def load_credentials():
    env_file = HERE / ".env"
    try:
        env = dict(line.split("=", 1) for line in env_file.read_text().splitlines()
                   if "=" in line and not line.startswith("#"))
        return env["ADMIN_EMAIL"], env["ADMIN_PASSWORD"]
    except (OSError, KeyError) as error:
        raise RuntimeError("Missing server-side Directus credentials") from error


def check_text(value, field):
    if not isinstance(value, str) or not value.strip() or len(value) > 4000:
        raise ValueError(f"Invalid {field}")
    return value.strip()


def normalize(row):
    slug = check_text(row.get("slug"), "slug")
    model = check_text(row.get("model"), "model")
    if not SLUG.fullmatch(slug):
        raise ValueError(f"Invalid slug: {slug}")
    category = row.get("category")
    if category not in ("handheld", "fixed"):
        raise ValueError(f"Invalid category in {model}")
    if row.get("status") not in ("draft", "published", "archived"):
        raise ValueError(f"Unknown status in {model}")
    image = check_text(row.get("image_path"), "image_path")
    if not IMAGE.fullmatch(image):
        raise ValueError(f"Invalid legacy image path for {model}")
    page = row.get("detail_page")
    if page is not None and (not isinstance(page, str) or not DETAIL.fullmatch(page)):
        raise ValueError(f"Invalid detail page for {model}")
    return {
        "slug": slug,
        "model": model,
        "category": category,
        "description": check_text(row.get("description"), "description"),
        "image": image,
        "detailPage": page,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true", help="Read-only compare")
    mode.add_argument("--preview", action="store_true", help="Write local preview JSON only")
    args = parser.parse_args()

    email, password = load_credentials()
    token = api_request("POST", "/auth/login", {
        "email": email, "password": password, "mode": "json"
    })["access_token"]

    rows = api_request("GET", "/items/products?fields=" + MODEL_FIELDS + "&limit=1000", token=token)
    if not isinstance(rows, list) or not 1 <= len(rows) <= 100:
        raise ValueError("Unexpected product count")
    rows.sort(key=lambda r: (r.get("sort") is None, r.get("sort") or 0, r.get("id") or 0))
    catalog = [normalize(row) for row in rows]
    if len({item["slug"] for item in catalog}) != len(catalog):
        raise ValueError("Duplicate slug(s) in Directus")
    published = sum(row["status"] == "published" for row in rows)
    drafts = sum(row["status"] == "draft" for row in rows)
    photos = [row["model"] for row in rows if row.get("main_image")]
    print(f"Directus connected; products: {len(rows)}; drafts: {drafts}; published in CMS: {published}")
    print("CMS records:", ", ".join(item["model"] for item in catalog))
    if photos:
        print("NOTICE: Directus uploads are not yet exported to the static website for:",
              ", ".join(photos))

    original_file = HERE / "catalog.json"
    if original_file.exists():
        original = json.loads(original_file.read_text(encoding="utf-8"))
        before = {item["slug"]: item for item in original}
        changes = [item["model"] for item in catalog if before.get(item["slug"]) != item]
        removed = [item["model"] for item in original if item["slug"] not in
                   {row["slug"] for row in catalog}]
        print("Changed/new models:", ", ".join(changes) or "(none)")
        print("Missing from CMS:", ", ".join(removed) or "(none)")

    if args.check:
        print("Read-only check passed: no files or website changed.")
        return

    preview = HERE / "catalog-preview.json"
    if preview.is_symlink():
        raise ValueError("Refusing to overwrite symlink")
    content = json.dumps(catalog, ensure_ascii=False, indent=2) + "\n"
    flags = os.O_WRONLY | os.O_CREAT | os.O_TRUNC
    fd = os.open(preview, flags, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as file:
        file.write(content)
    os.chmod(preview, 0o600)
    print("Saved LOCAL preview only:", preview)
    print("Not published. Drafts are included for testing; live publication requires an independent pipeline.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, TypeError, OSError, RuntimeError) as error:
        sys.exit("ERROR: " + str(error))
