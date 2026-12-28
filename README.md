# ALS GIS Commons

[Visit ALS GIS Commons](https://giscommons.boycedatascience.com/) · [Resource directory](https://giscommons.boycedatascience.com/resources/) · [My Places](https://giscommons.boycedatascience.com/my-places/) · [Approaching participants](https://giscommons.boycedatascience.com/resources/approaching-participants/) · [Question bank downloads](https://giscommons.boycedatascience.com/resources/questions/) · [Who gets ALS?](https://giscommons.boycedatascience.com/start/who-gets-als/) · [Synthetic training lab](https://giscommons.boycedatascience.com/training/linkage/)

ALS GIS Commons is an independent educational prototype developed by Danielle Boyce. It does not represent ALS TDI, GeoALS, Esri or other listed organizations. Inclusion does not imply endorsement.

The site brings together maps, data sets, question banks and training for amyotrophic lateral sclerosis (ALS) research. It introduces geographic information systems (GIS) through examples of environmental exposures, registry participation and access to care. Many methods also apply to other neurodegenerative diseases.

## Find the content

| Section | Source |
|---|---|
| Field guide, glossary and site policies | `docs/start/`, `docs/about/` |
| Directory and original draft questions | `docs/resources/`, `data/*.yml`, `scripts/directory.py` |
| My Places and participant guide | `docs/my-places/`, `scripts/my_places.py`, `docs/resources/approaching-participants.md` |
| Maps, StoryMaps and videos | `docs/maps/`, `data/videos.yml`, `scripts/generate.py` |
| Research methods, data sources and privacy | `docs/environment/`, `docs/standards/`, `docs/governance/` |
| Collaboration and proposal examples | `docs/work/`, `docs/grants/` |
| Travel methods, social indices and synthetic routes | `docs/environment/clinic-travel.md`, `docs/resources/indices.md`, `docs/training/clinic-access.md`, `docs/training/clinic-routes.py`, `docs/assets/clinic-access.js` |
| Training and synthetic exercises | `docs/start/learning-paths.md`, `docs/esri/`, `docs/training/`, `docs/assets/linkage.*` |
| Navigation and shared presentation | `mkdocs.yml`, `overrides/main.html`, `docs/assets/` |

## Maintain My Places

Keep only the blank, self-contained HTML toolkit in `docs/my-places/`. The build adds site navigation to the online version and leaves the offline download untouched. The Markdown overview gives site search direct links into the toolkit. When updating the HTML, check the section links, the offline download and a local save and restore with fictional answers. Never commit completed questionnaires.

## Edit the directory

To add or remove an entry, edit one YAML list. Use `data/teams.yml` for research teams, `data/instruments.yml` for questionnaires, `data/programs.yml` for study programs and related data, or `data/resources.yml` for other resources. Remove an entire entry from its title through its final field to unlist it. The MkDocs hook validates the entries, sorts them alphabetically and creates the directory and its CSV together.

```yaml
- title: Name used by the publisher
  kind: Data sets
  topics: [Exposure, Mapping]
  scope: Country or region
  access: Application
  url: https://example.org/project
  evidence_url: https://example.org/documentation
  note: Describe the documented fields, access route and a limitation in plain language.
```

- Choose a kind from People, Programs, Data sets, Questionnaires, Tools or Training.
- Choose topics from ALS surveillance, Care access, Exposure, Mapping, Place history, Registries, Social determinants of health or Standards.
- Use Public, Registration, Application, Contact or Varies for access to the described material. A public overview does not imply open participant data.
- Check the provider's source. Include the optional `evidence_url` if a second page documents the fields or methods. A list of study sites alone cannot establish collection of residential histories.
- Keep draft questions and synthetic data explicitly labeled. Use only public professional references for people. Avoid ranking or recommending organizations.

## Build and check

Run these commands from the repository root in a Python 3.12 environment.

```sh
python -m pip install -r requirements.txt
python scripts/generate.py
python -m mkdocs build --strict
python scripts/check_site.py
python scripts/test_clinic_routes.py
python -m mkdocs serve
```

The check verifies internal links, page anchors, directory counts and exclusion of board pages from the build. External links need separate checks. The video workflow proposes updates for review. Change the gallery generator or its YAML source before regenerating the Markdown.

Pushes to `main` trigger the existing GitHub Actions deployment. Publish the generated site through Pages. Do not serve the source tree as the site. The board exclusion applies only to the site build. Files committed to a public repository remain publicly accessible. Never add confidential materials or participant data to this repository.

## License

Original content is CC BY 4.0 and code is MIT. See [LICENSE](LICENSE). Linked materials retain their own terms. Public Sans and Source Serif 4 are bundled with their SIL Open Font Licenses in `docs/assets/fonts/`.
