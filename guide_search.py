"""Extract searchable sections from the rendered manuals, excluding site navigation."""
from html import unescape
import re


def plain(markup):
    text = re.sub(r'</?(?:span|code|kbd|em|strong|a|b|i)\b[^>]*>', '', markup)
    return ' '.join(unescape(re.sub(r'<[^>]+>', ' ', text)).split())


def search_entries(page, url):
    article = re.search(r'<article\b[^>]*>(.*?)</article>', page, re.S)[1]
    article = re.sub(r'<nav class="breadcrumbs".*?</nav>', '', article, flags=re.S)
    title = plain(re.search(r'<title>(.*?)</title>', page, re.S)[1]).removesuffix(' · Compukters')
    current = re.search(r'<a class="sidebar-link" [^>]*aria-current="page">(.*?)</a>', page)
    label = plain(current[1]) if current else ''
    if label in ('Overview', 'Обзор'):
        section = re.search(r'<details class="sidebar-section"[^>]* open>\s*<summary>(.*?)</summary>', page)
        label = plain(section[1]) if section else title
    label = label or title
    parts = re.split(r'<h[23] id="([^"]+)"[^>]*>(.*?)</h[23]>', article, flags=re.S)
    yield dict(url=url, title=label, original=title, heading='', text=plain(parts[0]))
    for anchor, heading, body in zip(parts[1::3], parts[2::3], parts[3::3]):
        yield dict(url=url + '#' + unescape(anchor), title=label, original=title,
                   heading=plain(heading), text=plain(body))
