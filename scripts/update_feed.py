#!/usr/bin/env python3
"""Build a small public lead feed from Google News RSS search results."""
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
import json
import re
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from html import unescape
from pathlib import Path

QUERIES = [
    'BSc computer science internship India',
    'computer science undergraduate research internship India',
    'computer science student scholarship India undergraduate',
    'NIMCET MCA entrance admission India',
    'MAH MCA CET Maharashtra entrance admission',
    'CUET PG MSc Computer Science entrance admission India',
    'MSc Computer Science entrance exam India university admission',
]
BASE = 'https://news.google.com/rss/search?q={}&hl=en-IN&gl=IN&ceid=IN:en'
HEADERS = {'User-Agent': 'CampusCompass/1.0 (student opportunity feed)'}

def clean(text):
    return re.sub(r'\s+', ' ', unescape(re.sub(r'<[^>]+>', ' ', text or ''))).strip()

def main():
    found = {}
    for query in QUERIES:
        url = BASE.format(urllib.parse.quote(query))
        req = urllib.request.Request(url, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=25) as response:
            root = ET.fromstring(response.read())
        for item in root.findall('./channel/item'):
            title = clean(item.findtext('title'))
            link = (item.findtext('link') or '').strip()
            desc = clean(item.findtext('description'))
            source_el = item.find('source')
            source = clean(source_el.text if source_el is not None else '') or 'Google News result'
            raw_date = (item.findtext('pubDate') or '').strip()
            try:
                published = parsedate_to_datetime(raw_date).astimezone(timezone.utc).isoformat()
            except (TypeError, ValueError, OverflowError):
                published = ''
            if not title or not link:
                continue
            found[link] = {'title': title, 'url': link, 'description': desc[:420], 'source': source, 'published': published}
    items = sorted(found.values(), key=lambda x: x['published'], reverse=True)[:80]
    output = {'updated': datetime.now(timezone.utc).isoformat(), 'items': items}
    Path(__file__).resolve().parents[1].joinpath('opportunities.json').write_text(json.dumps(output, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(f'Wrote {len(items)} opportunity leads')

if __name__ == '__main__':
    main()
