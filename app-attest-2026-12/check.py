"""Fetch every source in sources.json, check each quote against the fetched text, request a Wayback copy
of each URL not yet archived, and write SOURCES.md.

python3 check.py            check quotes and write SOURCES.md
python3 check.py --archive  also request Wayback copies
"""
import html, json, re, sys, time, urllib.request
from pathlib import Path

HERE = Path(__file__).parent
HEAD = """# Sources: Could Macs and iPhones with App Attest be the next permissionless TEE platform?

Each entry quotes the words of the draft it supports, then the source: the original link and an archived copy requested from the Wayback Machine from 16 to 17 December 2026 (for a page saved shortly before, the Wayback Machine returns that earlier copy), or the reason no copy was made. Links to code are pinned to a commit. `sources.json` holds the same entries with the exact quote strings and whether each was found in the fetched source text; `python3 check.py` refetches the sources, rechecks the quotes and rewrites this file.

Checked against the Google Doc as exported to markdown on 17 December 2026 (sha256 `1a1d2d949ae99f42b4af5b321d7e98f6e8ed4e918e586cf0f2664e1ec8607411`), the text published at safehivemind.com/posts/app-attest-devproof on that day; the export carries no revision id."""
UA = {'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64)'}


def get(url, timeout=60):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=timeout)


def apple_text(o, out):
    if isinstance(o, dict):
        if o.get('type') == 'text': out.append(o.get('text', ''))
        if o.get('type') == 'codeVoice': out.append(o.get('code', ''))
        for k, v in o.items():
            if k != 'references': apple_text(v, out)
    elif isinstance(o, list):
        for v in o: apple_text(v, out)
    return out


def fetch_text(url):
    url = url.split('#')[0]
    m = re.match(r'https://github\.com/([^/]+/[^/]+)/blob/([0-9a-f]{40})/(.+)', url)
    if m: return get(f'https://raw.githubusercontent.com/{m[1]}/{m[2]}/{m[3]}').read().decode('utf-8', 'replace')
    m = re.match(r'https://developer\.apple\.com/documentation/(.+?)/?$', url)
    if m: return ''.join(apple_text(json.load(get(f'https://developer.apple.com/tutorials/data/documentation/{m[1].lower()}.json')), []))
    s = get(url).read().decode('utf-8', 'replace')
    s = re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ', s)
    return html.unescape(re.sub(r'(?s)<[^>]+>', ' ', s))


def norm(s):
    for a, b in {'’': "'", '‘': "'", '“': '"', '”': '"', ' ': ' '}.items(): s = s.replace(a, b)
    return re.sub(r'\s+', ' ', re.sub(r'[*`\\]', '', s)).strip()


def archive(url):
    for wait in (60, 180, 0):
        try:
            r = get('https://web.archive.org/save/' + url, timeout=180)
            return r.url if '/web/' in r.url else f'ARCHIVE FAILED: no snapshot URL returned ({r.status})'
        except Exception as e:
            if '429' not in str(e) or not wait: return f'ARCHIVE FAILED: {e}'
            time.sleep(wait)


entries = json.loads((HERE / 'sources.json').read_text())
texts = {}
for e in entries:
    for u in e['urls']:
        if u in texts: continue
        try: texts[u] = norm(fetch_text(u))
        except Exception as ex: texts[u] = None; print('fetch failed', u, ex, file=sys.stderr)
    fetched = [texts[u] for u in e['urls'] if texts[u] is not None]
    e['quote_check'] = {q: ('verified' if any(norm(q) in t for t in fetched) else 'not found' if fetched else 'not fetched')
                        for q in e['quotes']}
    e['fetch_failed'] = [u for u in e['urls'] if texts[u] is None]
if '--archive' in sys.argv:
    todo = sorted({u for e in entries for u in e['urls'] if not e['archived'].get(u, '').startswith('https://web.archive.org/')})
    for u in todo:
        a = archive(u); print(u, '->', a, file=sys.stderr, flush=True)
        for e in entries:
            if u in e['urls']: e['archived'][u] = a
        (HERE / 'sources.json').write_text(json.dumps(entries, indent=1, ensure_ascii=False) + '\n')
        time.sleep(10)
(HERE / 'sources.json').write_text(json.dumps(entries, indent=1, ensure_ascii=False) + '\n')


def link(e, u):
    a = e['archived'].get(u, 'ARCHIVE FAILED: not requested')
    return f'- <{u}> ([archived copy]({a}))' if a.startswith('https://') else f'- <{u}> (archive failed: {a.removeprefix("ARCHIVE FAILED: ")})'


urls = {u for e in entries for u in e['urls']}
archived = {u for e in entries for u, a in e['archived'].items() if a.startswith('https://')}
out = [HEAD, '', f'{len(entries)} claims, {len(urls)} distinct source URLs, {len(archived)} archived. '
       f'Claims with no public source are marked.', '']
for e in entries:
    out.append(f'{e["note"]}. "{e["claim_excerpt"]}"  \n   {e["text"]}')
    out += ['   ' + link(e, u) for u in e['urls']]
    if e['draft_link']: out.append(f'   - The draft links {e["draft_link"]}; the link above is pinned to a commit.')
    if e['data']: out.append(f'   - Data: [`{e["data"]}`]({e["data"]})')
    if e['fetch_failed']: out.append('   - Refused an automated fetch, so not text-checked: ' + ', '.join(e['fetch_failed']))
    bad = [q for q, v in e['quote_check'].items() if v != 'verified']
    if bad: out.append('   - Quotes not found in the fetched text: ' + '; '.join(f'"{q}" ({e["quote_check"][q]})' for q in bad))
    out.append('')
(HERE / 'SOURCES.md').write_text('\n'.join(out))
print(sum(len(e['quotes']) for e in entries), 'quotes,', sum(v == 'verified' for e in entries for v in e['quote_check'].values()), 'verified')
