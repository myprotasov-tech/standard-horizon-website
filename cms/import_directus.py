#!/usr/bin/env python3
"""One-time Directus catalog import. --check is read only; --apply adds drafts."""
import argparse
import json
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

root = Path(__file__).resolve().parent
base = 'http://127.0.0.1:8055'
fields = [
    ('model', 'string', 'input', True), ('slug', 'string', 'input', True),
    ('category', 'string', 'select-dropdown', True),
    ('description', 'text', 'input-multiline', True),
    ('image_path', 'string', 'input', False), ('detail_page', 'string', 'input', False),
    ('body', 'text', 'input-rich-text-html', False),
    ('specifications', 'text', 'input-multiline', False),
    ('seo_title', 'string', 'input', False),
    ('seo_description', 'text', 'input-multiline', False),
]
parser = argparse.ArgumentParser()
mode = parser.add_mutually_exclusive_group(required=True)
mode.add_argument('--check', action='store_true')
mode.add_argument('--apply', action='store_true')
args = parser.parse_args()

try:
    env = dict(s.split('=', 1) for s in (root / '.env').read_text().splitlines()
               if s and not s.lstrip().startswith('#') and '=' in s)
    email, password = env['ADMIN_EMAIL'], env['ADMIN_PASSWORD']
    catalog = json.loads((root / 'catalog.json').read_text(encoding='utf-8'))
    assert len(catalog) == 9
    assert len({p['slug'] for p in catalog}) == 9
    for p in catalog:
        assert re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', p['slug'])
        assert p['category'] in ('handheld', 'fixed')
        assert p['model'] and p['description']
        assert re.fullmatch(r'\.\./assets/products/[A-Za-z0-9._-]+\.(?:jpg|jpeg|png|webp)', p['image'])
        assert not p.get('detailPage') or re.fullmatch(r'\.\./products/[A-Za-z0-9._-]+\.html', p['detailPage'])
except (OSError, KeyError, ValueError, AssertionError, TypeError) as err:
    sys.exit('Source configuration or catalog invalid: ' + str(err))

opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
token = None

def call(method, path, body=None):
    global token
    data = None if body is None else json.dumps(body, ensure_ascii=False).encode('utf-8')
    headers = {'Accept': 'application/json'}
    if data is not None:
        headers['Content-Type'] = 'application/json'
    if token:
        headers['Authorization'] = 'Bearer ' + token
    req = urllib.request.Request(base + path, data=data, headers=headers, method=method)
    try:
        with opener.open(req, timeout=20) as r:
            return json.loads(r.read().decode('utf-8'))
    except urllib.error.HTTPError as e:
        raise RuntimeError(f'Directus {method} {path}: HTTP {e.code} (see Directus logs)') from None
    except urllib.error.URLError:
        raise RuntimeError('Directus local API is unavailable') from None

try:
    token = call('POST', '/auth/login', {'email': email, 'password': password, 'mode': 'json'})['data']['access_token']
    assert call('GET', '/collections/products')['data']['collection'] == 'products'
    have = {f['field']: f['type'] for f in call('GET', '/fields/products')['data']}
    for key, typ, *_ in fields:
        if key in have and have[key] != typ:
            raise RuntimeError('Incompatible field already exists: ' + key)
    missing = [field for field in fields if field[0] not in have]
    print('Login OK. Products verified:', ', '.join(p['model'] for p in catalog))
    print('Fields to add:', ', '.join(f[0] for f in missing) or '(none)')
    if args.check:
        print('Read-only check completed. No changes made.')
        sys.exit(0)

    for key, typ, interface, required in missing:
        meta = {'interface': interface, 'required': required}
        if key == 'category':
            meta['options'] = {'choices': [
                {'text': 'Портативная', 'value': 'handheld'},
                {'text': 'Стационарная', 'value': 'fixed'},
            ]}
        call('POST', '/fields/products', {'field': key, 'type': typ, 'meta': meta})
        print('Created field:', key)
    existing = call('GET', '/items/products?fields=id,slug&limit=1000')['data']
    seen = {row.get('slug') for row in existing}
    if None in seen or len(seen) != len(existing) or len(existing) >= 1000:
        raise RuntimeError('Existing rows need manual review before import')
    imported = 0
    for idx, p in enumerate(catalog, 1):
        if p['slug'] in seen:
            print('Skipped existing:', p['model'])
            continue
        call('POST', '/items/products', {
            'model': p['model'], 'slug': p['slug'], 'category': p['category'],
            'description': p['description'], 'image_path': p['image'],
            'detail_page': p.get('detailPage'), 'status': 'draft', 'sort': idx * 10,
        })
        imported += 1
        print('Created draft:', p['model'])
    print(f'Done: {imported} imported, {9-imported} skipped. Website untouched.')
except (RuntimeError, KeyError, AssertionError, TypeError) as err:
    sys.exit('Import stopped: ' + str(err))
