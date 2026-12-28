"""Serve My Places full-page, keeping its offline file and privacy controls intact."""
import csv
import io
import json
import re
from html import escape
from pathlib import Path

from mkdocs.structure.files import File

from mkdocs.exceptions import PluginError

FILE = 'My_Places_Environmental_History_Toolkit.html'
BAR = '''<div class="commons" role="navigation" aria-label="{site_name}">
  <div class="wrap">
    <a href="../"><span aria-hidden="true">← </span>{site_name}</a>
    <a href="../resources/approaching-participants/" target="_blank" rel="noopener noreferrer"
       aria-label="Approaching participants (opens in a new tab)">Approaching participants <svg width="12" height="12" viewBox="0 0 12 12" aria-hidden="true"><path d="M2 10L10 2M3 2h7v7" fill="none" stroke="currentColor" stroke-width="1.5"/></svg></a>
    <a href="./{toolkit}" download>Download blank toolkit <span aria-hidden="true">↓</span></a>
  </div>
</div>'''
STYLE = '''<style>
.commons {background:#113f37}
.commons .wrap {display:flex;align-items:center;gap:0 24px;flex-wrap:wrap}
.commons a {padding:10px 0;color:white;font-size:14px;text-decoration:none}
.commons a:first-child {margin-right:auto}
.commons a:hover,.commons a:focus-visible {text-decoration:underline;outline-color:white}
@media(max-width:680px) {
  .commons .wrap {column-gap:14px;justify-content:space-between}
  .commons a {padding:6px 0;font-size:13px}
  .commons a:last-child {display:none}
}
@media(min-width:681px) {.offline-link {display:none}}
</style>'''
CREDIT = '''<div class="wrap">
  <a class="offline-link" href="./{toolkit}" download>Download blank toolkit ↓</a>
  <span>{site_name} is independent. It does not represent ALS TDI, GeoALS, Esri or any listed organization.</span>
</div>'''
# The original hash router interprets #main as a request to return to the map.
SKIP = '''<script>
document.querySelector(".skip").addEventListener("click", function (event) {
  event.preventDefault();
  document.getElementById("main").focus();
});
</script>'''


def on_post_page(output, page, config, **kwargs):
    if page.file.src_uri != 'my-places/index.md':
        return output
    # Material indexes the Markdown overview. Keep theme scripts off the form.
    html = Path(page.file.abs_src_path).with_name(FILE).read_text(encoding='utf-8')
    site_name = escape(config.site_name)
    html = html.replace('</title>', f' | {site_name}</title>', 1)
    for marker, value in (('</head>', STYLE),
                          ('<header>', BAR.format(site_name=site_name, toolkit=FILE)),
                          ('</footer>', CREDIT.format(site_name=site_name, toolkit=FILE)),
                          ('</body>', SKIP)):
        if html.count(marker) != 1:
            raise PluginError(f'Check the My Places integration at {marker}')
        html = html.replace(marker, value + marker)
    return html


def on_files(files, config, **kwargs):
    """Make the complete bank available without opening the interactive filters."""
    source = Path(config.docs_dir, 'my-places', FILE).read_text(encoding='utf-8')
    match = re.search(r'<script type="application/json" id="data">(.*?)</script>', source, re.S)
    bank = json.loads(match[1])
    if len(bank['rows']) != 473:
        raise PluginError('Update the My Places counts on the home and question bank pages.')
    output = io.StringIO()
    writer = csv.writer(output, quoting=csv.QUOTE_ALL)
    writer.writerow(['Local ID', 'Study or proposal', 'Research context', 'Version', 'Evidence',
                     'Source locator', 'Paraphrase or original proposal', 'Format', 'Window or trigger',
                     'Topic', 'Source concept label (local)', 'Suggested shared field', 'Fit to concept',
                     'Reason', 'Translation guardrail', 'Candidate standard or model',
                     'Possible ECTO term only if supported', 'Source link', 'Source scope',
                     'Limitations', 'Mapping status'])
    for row in bank['rows']:
        source = bank['sources'][row['source']]
        cells = [row['id'], source['name'], source['disease'], source['version'],
                 *(row[k] for k in ('evidence', 'ref', 'prompt', 'format', 'window', 'topic',
                                    'concept', 'key', 'fit', 'reason', 'rule', 'hint', 'term')),
                 source['url'], source['scope'], source['limitations'], 'Proposed, unvalidated']
        # Match the standalone export, including spreadsheet formula protection.
        writer.writerow("'" + v if re.match(r'^\s*[=+@-]', v) else v for v in cells)
    files.append(File.generated(config, 'my-places/My_Places_crosswalk.csv',
                                content='\ufeff' + output.getvalue().rstrip('\r\n')))
    return files
