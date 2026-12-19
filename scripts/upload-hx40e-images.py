#!/usr/bin/env python3
"""Upload HX40E accessory images to Directus; rerunnable, no credentials stored."""
import getpass
import json
import mimetypes
import sys
import urllib.error
import urllib.parse
import urllib.request
import uuid

CMS = "https://cms.standardhorizon.ru"
RAW = "https://raw.githubusercontent.com/myprotasov-tech/standard-horizon-website/main/"
ITEMS = [
  [
    "CAT460",
    "assets/accessories/cat460-antenna.jpg"
  ],
  [
    "SBH-27",
    "assets/accessories/SBH-27.jpg"
  ],
  [
    "SAD-25",
    "assets/accessories/yaesu-sad25c.jpg.webp"
  ],
  [
    "E-DC-19A",
    "assets/accessories/E-DC-19A.jpg"
  ],
  [
    "SHB-19",
    "assets/accessories/SHB-19.jpg"
  ],
  [
    "Ремешок на руку",
    "assets/images/hx40e-wrist-strap-photo.svg"
  ],
  [
    "Руководство пользователя",
    "assets/images/hx40e-paper-manual.svg"
  ],
  [
    "SSM-14A",
    "assets/accessories/SSM-14A_SS.jpg"
  ],
  [
    "SEP-10A",
    "assets/accessories/SEP-10A.jpg"
  ],
  [
    "MH-73A4B",
    "assets/accessories/MH-73.jpg"
  ],
  [
    "SSM-64A",
    "assets/accessories/SSM-64A.jpg"
  ],
  [
    "SSM-55A",
    "assets/accessories/SSM-55A.jpg"
  ],
  [
    "CN-3",
    "assets/accessories/cn-3.jpg"
  ],
  [
    "SHC-29",
    "assets/accessories/SHC-29.jpg"
  ]
]

def request(url, method="GET", data=None, token=None, content_type=None):
    headers = {"User-Agent": "standardhorizon-hx40e-image-import/1.0"}
    if token:
        headers["Authorization"] = "Bearer " + token
    if content_type:
        headers["Content-Type"] = content_type
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    with urllib.request.urlopen(req, timeout=40) as response:
        return response.read()

def json_request(path, method="GET", payload=None, token=None):
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    return json.loads(request(CMS + path, method, data, token, "application/json" if data is not None else None))

def multipart_upload(filename, body, title, token):
    boundary = "hx40e-" + uuid.uuid4().hex
    mime = mimetypes.guess_type(filename)[0] or "application/octet-stream"
    def part(name, value):
        return (("--" + boundary + "\r\nContent-Disposition: form-data; name=\"" + name + "\"\r\n\r\n").encode() + value.encode("utf-8") + b"\r\n")
    content = part("title", title)
    content += (("--" + boundary + "\r\nContent-Disposition: form-data; name=\"file\"; filename=\"" + filename + "\"\r\nContent-Type: " + mime + "\r\n\r\n").encode() + body + b"\r\n")
    content += ("--" + boundary + "--\r\n").encode()
    return json.loads(request(CMS + "/files", "POST", content, token, "multipart/form-data; boundary=" + boundary))["data"]["id"]

def main():
    print("HX40E: upload images for 14 existing accessories (no publication).")
    email = input("Directus admin email: ").strip()
    password = getpass.getpass("Directus password (hidden): ")
    try:
        token = json_request("/auth/login", "POST", {"email": email, "password": password})["data"]["access_token"]
    except Exception as e:
        print("Login failed:", e)
        return 1
    del password
    params = urllib.parse.urlencode({"filter[product][_eq]": 1, "fields": "id,name,image,category", "limit": 100})
    try:
        records = json_request("/items/product_accessories?" + params, token=token)["data"]
    except Exception as e:
        print("Could not read accessories:", e)
        return 1
    by_name = {}
    for row in records:
        by_name.setdefault(row["name"], []).append(row)
    for name, path in ITEMS:
        rows = by_name.get(name, [])
        if len(rows) != 1:
            print("SKIP", name, "- expected exactly one matching row, got", len(rows))
            continue
        row = rows[0]
        if row.get("image"):
            print("OK", name, "- image already linked")
            continue
        url = RAW + urllib.parse.quote(path, safe="/")
        try:
            image_bytes = request(url)
            filename = path.rsplit("/", 1)[-1]
            file_id = multipart_upload(filename, image_bytes, "HX40E - " + name, token)
            json_request("/items/product_accessories/" + str(row["id"]), "PATCH", {"image": file_id}, token)
            print("UPLOADED", name, file_id)
        except Exception as e:
            print("ERROR", name, str(e))
    print("Finished. Records remain in draft; rerun to retry missing images.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
