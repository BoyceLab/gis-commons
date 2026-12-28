"""Build an alphabetical, progressively enhanced directory and a matching CSV."""
import csv
import io
from html import escape
from pathlib import Path
from urllib.parse import urlsplit
from posixpath import relpath

import yaml
from mkdocs.exceptions import PluginError
from mkdocs.structure.files import File

ROOT = Path(__file__).resolve().parents[1]
SOURCES = ('instruments', 'programs', 'resources', 'teams')
TYPES = {
    'People': 'People & teams', 'Programs': 'Programs & organizations',
    'Data sets': 'Data sets', 'Questionnaires': 'Question banks',
    'Tools': 'Tools & standards', 'Training': 'Training',
}
TOPICS = ['ALS surveillance', 'Care access', 'Exposure', 'Mapping', 'Place history', 'Registries', 'Social determinants of health', 'Standards']
ACCESS = ['Public', 'Registration', 'Application', 'Contact', 'Varies']
FIELDS = ['title', 'kind', 'topics', 'scope', 'access', 'note', 'url', 'evidence_url']


def read_entries():
    entries = {}
    for source in SOURCES:
        for row in yaml.safe_load((ROOT / f'data/{source}.yml').read_text(encoding='utf-8')):
            key = row['title'].casefold()
            if key in entries or set(row) - set(FIELDS) or not all(row.get(k) for k in FIELDS[:-1]):
                raise PluginError(f'Duplicate or incomplete directory entry: {key}')
            if (row['kind'] not in TYPES or row['access'] not in ACCESS
                    or not set(row['topics']) <= set(TOPICS)):
                raise PluginError(f'Unknown directory label: {key}')
            for field in ['url', 'evidence_url']:
                if field in row:
                    parsed = urlsplit(row[field])
                    if parsed.scheme != 'https' or not parsed.netloc:
                        raise PluginError(f'Expected HTTPS link for {key}')
            entries[key] = dict(row, topics=', '.join(row['topics']))
    return [entries[key] for key in sorted(entries)]


def on_files(files, config, **kwargs):
    global entries
    entries = read_entries()
    output = io.StringIO()
    writer = csv.DictWriter(output, fieldnames=FIELDS)
    writer.writeheader()
    writer.writerows(entries)
    files.append(File.generated(config, 'resources/gis-commons.csv', content=output.getvalue()))
    return files


def options(values):
    if isinstance(values, list):
        values = {item: item for item in values}
    return ''.join(f'<option value="{escape(value)}">{escape(label)}</option>'
                   for value, label in values.items())


def record(row, site_url):
    d = {k: escape(v) for k, v in row.items()}
    evidence = (f' <a class="gc-evidence" href="{d["evidence_url"]}">Supporting source</a>'
                if d.get('evidence_url') else '')
    # Local entries also work on previews and installations under a path prefix.
    if row["url"].startswith(site_url):
        d["url"] = escape(relpath(row["url"][len(site_url):], "resources") + "/")
    return (f'<li data-kind="{d["kind"]}" data-access="{d["access"]}" data-topics="{d["topics"]}">'
            f'<div><span>{escape(TYPES[row["kind"]])}</span><small>{d["scope"]}</small></div>'
            f'<div><a class="gc-source" href="{d["url"]}">{d["title"]}</a>'
            f'<p>{d["note"]}{evidence}</p><small>{d["topics"]}</small></div>'
            f'<div class="gc-access">{d["access"]}</div></li>')


def on_page_markdown(markdown, page, config, **kwargs):
    if page.file.src_uri != 'resources/index.md':
        return markdown
    return (markdown.replace('<!-- resource-types -->', options(TYPES))
            .replace('<!-- topics -->', options(TOPICS))
            .replace('<!-- access -->', options(ACCESS))
            .replace('<!-- count -->', str(len(entries)))
            .replace('<!-- entries -->', '\n'.join(record(row, config.site_url) for row in entries)))
