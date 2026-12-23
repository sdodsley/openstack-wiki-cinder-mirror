# OpenStack wiki mirror: Cinder and third-party CI pages

wiki.openstack.org no longer answers. This repository holds copies of its Cinder and third-party CI
pages, recovered on 2026-12-23 from the Internet Archive Wayback Machine.

**Browse it: <https://sdodsley.github.io/openstack-wiki-cinder-mirror/>**

The newest real capture of any page here is dated 2026-09-18; the oldest is 2011-03-25.

## What is here

| Path | Contents |
| --- | --- |
| `docs/` | The browsable HTML version served by GitHub Pages: home page, filterable CI-systems table, full-text search, and every page with its earlier versions. Also works offline: open `docs/index.html` |
| `INDEX.md` | Every recovered page, with capture counts and dates, linked to its Markdown copy |
| `third-party-ci-systems.md` / `.csv` | One row per `ThirdPartySystems/<name>` page: system name, Gerrit account, contact, intent, structure, method, OpenStack programs, status |
| `pages/` | Markdown copy of the newest archived version of each page (463 pages) |
| `history/` | Earlier distinct versions of a page, named by the first capture that showed that content (270 files) |
| `raw/` | The original HTML of every capture (1,435 files), one folder per page |
| `files/` | 20 original uploads: four PDFs, diagrams and Cinder PTG team photos |
| `index/` | Wayback index listings, the download manifests, and `versions.tsv` (every distinct version of every page) |
| `tools/` | The scripts that built this set |

Page groups:

- **Cinder pages (107):** the main Cinder page (58 distinct versions, 2013 to 2026), PTG and mid-cycle
  summaries from Pike to Hibiscus, `Cinder/tested-3rdParty-drivers`, `Cinder/how-to-contribute-a-driver`,
  `Cinder/third-party-ci-status`, `Cinder/certified-drivers`, `CinderSupportMatrix`, `CinderMeetings`,
  driver and blueprint pages, and the three Cinder sprint (mid-cycle meetup) pages: Kilo, Liberty and Mitaka.
- **Third-party CI pages (301):** `ThirdPartySystems` (10 versions, 2015 to 2026), 281 per-system pages,
  `Meetings/ThirdParty`, `ThirdPartyCIWorkingGroup`, the CI templates and category listings.
- **Related pages (41):** volume feature and driver pages, `Manila` (main page only), `CrossProjectLiaisons`,
  and the `Sprints` listing of all OpenStack sprints with `Sprints/Guidelines`.
- **Pre-2013 pages (14):** pages from the wiki's earlier URL layout, including the 2012 Cinder page.

## Reading the copies

Each page shows the original URL, the Wayback Machine capture it came from, the first and last capture
dates on which that exact content was seen, and the wiki revision number. Links between wiki pages point
at the copy in this set when there is one, and at the Wayback Machine otherwise.

The wiki's pages did not show a "last modified" date, so the revision number and capture dates are the
only indication of age. A higher revision number means a later edit.

Status fields on the CI pages say what the page said when it was last captured. They are not the state
of any CI system today.

## Limits

- **Bot-challenge captures.** From July 2026 the wiki answered some crawler requests with an "Anubis"
  bot-challenge page instead of the content. Twelve captures are of that page and are skipped; they are
  listed in `index/bot_challenge_captures.tsv`. For those pages the newest copy here is the last real capture.
- **Pages with nothing usable (17),** listed in `index/pages_without_content.txt`. Most were blank on the
  wiki itself; four exist only as bot-challenge captures; one capture (`ThirdPartySystems/Fuel_Packaging_CI`,
  2016) is in the Wayback index but could not be retrieved.
- **Pages never archived.** Some CI pages linked from the wiki's own listings have no capture at all, for
  example `ThirdPartySystems/KIOXIA_CI`, `QNAP_CI`, `Intel-PMEM-CI`, `HPE_AlletraMP_*_CI`, `Weka_CI`,
  `VASTData_Manila_CI`, `Hitachi_CI`, `DellEMC_PowerScale_CI`.
- **Only the Wayback Machine was usable.** archive.today is behind a CAPTCHA, and Common Crawl's index
  returned gateway timeouts on the day; neither contributed anything.
- **Edit history is partial.** Versions exist only where a crawler happened to capture the page; the wiki's
  own revision history and wikitext source are not recoverable from these captures.
- Page names that differ only in letter case get `~2` appended to the second one's file name, so the set
  also works on case-insensitive file systems.

## Rebuilding or extending

Run from the repository root, with Python 3 and curl:

```
python -I tools/cdx_keys.py <keys.txt> index/manifestN.tsv     # look up captures for more page names
python -I tools/fetch_captures.py . 4                          # download anything in index/manifest*.tsv not yet in raw/
python -I tools/check_raw.py . --fix                           # decompress gzip captures in place
python -I tools/convert.py .                                   # rebuild pages/, history/, INDEX.md and the CI summary
python -I tools/build_site.py .                                # rebuild docs/ (the HTML version)
python -I tools/check_site.py docs                             # confirm every internal link in docs/ resolves
```

`convert.py` deletes and rebuilds `pages/` and `history/` on every run, and `build_site.py` does the same
for `docs/`; `raw/` is never modified by either.

The HTML pages in `docs/` carry the wiki's own page markup reduced to an allow-list of tags and attributes:
scripts, forms, frames and event handlers are removed, and the pages forbid script execution.

## Licence

The wiki content (everything under `raw/`, `pages/`, `history/`, `files/` and the page bodies in `docs/`)
was published by its authors on wiki.openstack.org under the
[Creative Commons Attribution 3.0](https://creativecommons.org/licenses/by/3.0/) licence and remains
theirs. The full text is in `LICENSE`. The scripts in `tools/` are under the Apache License 2.0, in
`tools/LICENSE`.
