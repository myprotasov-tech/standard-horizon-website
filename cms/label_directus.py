#!/usr/bin/env python3
"""Apply Russian editor labels to the existing Standard Horizon Directus collection.

--check is read-only. --apply changes only collection/field metadata,
not product records, website files, server settings, or permissions.
"""
import argparse
import json
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

BASE = "http://127.0.0.1:8055"
DIRECTORY = Path(__file__).resolve().parent
LABELS = {
    "status": "Статус",
    "sort": "Порядок в каталоге",
    "model": "Модель",
    "slug": "Адрес карточки (slug)",
    "category": "Категория",
    "description": "Краткое описание",
    "image_path": "Путь к изображению на сайте",
    "detail_page": "Путь к странице модели",
    "body": "Подробное описание",
    "specifications": "Технические характеристики",
    "seo_title": "SEO: заголовок Title",
    "seo_description": "SEO: описание Description",
    "date_created": "Дата создания",
    "user_created": "Создал",
    "date_updated": "Дата изменения",
    "user_updated": "Изменил",
}

parser = argparse.ArgumentParser(description=__doc__)
actions = parser.add_mutually_exclusive_group(required=True)
actions.add_argument("--check", action="store_true", help="Read-only verification")
actions.add_argument("--apply", action="store_true", help="Update Directus display metadata")
args = parser.parse_args()

try:
    env = dict(line.split("=", 1) for line in (DIRECTORY / ".env").read_text().splitlines()
               if "=" in line and not line.lstrip().startswith("#"))
    email, password = env["ADMIN_EMAIL"], env["ADMIN_PASSWORD"]
except (OSError, KeyError) as e:
    sys.exit("Cannot read protected local admin configuration: " + type(e).__name__)

opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
token = None

def api(method, path, body=None):
    data = json.dumps(body, ensure_ascii=False).encode("utf-8") if body is not None else None
    headers = {"Accept": "application/json"}
    if data is not None:
        headers["Content-Type"] = "application/json"
    if token:
        headers["Authorization"] = "Bearer " + token
    req = urllib.request.Request(BASE + path, data=data, headers=headers, method=method)
    try:
        with opener.open(req, timeout=20) as response:
            return json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as error:
        raise RuntimeError(f"Directus {method} {path}: HTTP {error.code}") from None
    except urllib.error.URLError:
        raise RuntimeError("Cannot reach local Directus API") from None

try:
    token = api("POST", "/auth/login", {
        "email": email, "password": password, "mode": "json"
    })["data"]["access_token"]
    info = api("GET", "/collections/products")["data"]
    if info.get("collection") != "products":
        raise RuntimeError("Expected collection products")
    field_info = {item["field"]: item for item in api("GET", "/fields/products")["data"]}
    missing = set(LABELS) - set(field_info)
    if missing:
        raise RuntimeError("Missing expected fields: " + ", ".join(sorted(missing)))
    updates = [(key, label) for key, label in LABELS.items()
               if (field_info[key].get("meta") or {}).get("display_name") != label]
    print(f"Connected to Directus; fields: {len(field_info)}; labels to update: {len(updates)}")
    if args.check:
        print("Read-only verification complete. Nothing changed.")
    else:
        for key, label in updates:
            api("PATCH", "/fields/products/" + urllib.parse.quote(key), {
                "meta": {"display_name": label}
            })
            print("Updated:", key, "->", label)
        collection_meta = info.get("meta") or {}
        if collection_meta.get("display_template") != "{{model}}" or collection_meta.get("note") != "Каталог морских УКВ-радиостанций Standard Horizon":
            api("PATCH", "/collections/products", {"meta": {
                "display_template": "{{model}}",
                "note": "Каталог морских УКВ-радиостанций Standard Horizon",
            }})
        print("Done. Product records and public website were not modified.")
except (RuntimeError, ValueError, KeyError, TypeError) as error:
    sys.exit("Stopped: " + str(error))
