# The Zinger Lab website

Live at **https://www.thezingerlab.com**, hosted free on GitHub Pages.

## What is in this folder

| Path | What it is |
|---|---|
| `index.html` | The whole site: pages, text, styles and scripts |
| `img/team/` | Headshots (480 × 480, grey studio background) |
| `img/life/` | Lab life photos, by event |
| `img/funders/` | Funder logos |
| `img/` | Lab logo, Technion seal, chameleon, favicons, group photo |
| `CNAME` | Tells GitHub Pages to serve the site at www.thezingerlab.com |
| `.nojekyll` | Tells GitHub Pages to publish the files as they are |

## How to update the site

The easiest way is to ask Claude: describe the change and attach any files, for example
"Update the Zinger Lab website: new paper in ACS Nano (DOI …), Hila graduated, photos from the Hanukkah party are attached."

The website person can also edit `index.html` directly on GitHub (pencil icon → edit → Commit changes).
The site updates within about a minute. All the content is in plain lists near the end of `index.html`:

| To change | Look for |
|---|---|
| News | `const news=[` |
| Research programs | `const programs=[` |
| Team members | `teamlist` (current) and `alumni` |
| Headshots | add `img/team/first-last.jpg` and add `first-last` to `const PH=[` |
| Publications | `const pubs=[` (authors, title, journal, year, details, type a/r/p, corresponding 1/0) |
| Article links / PDFs | `const links={}` (add a DOI or a PDF file name per paper; PDFs go in `pdfs/`) |
| Journal covers | `const covers={}` (images go in `img/covers/`) |
| Patents | `const pats=[` |
| Outreach | `const outs=[` |
| Lab life albums | `const albums=` |
| Numbers row | `data-n="…"` in the "lab in numbers" block |

## Monthly routine

First Sunday of each month: collect new papers, people, awards and events from the lab and send one update.
Every January: refresh citations, h-index and lecture counts, re-read the Research and Values text, and update the
"last updated" date on the Accessibility page.

## Accessibility

The site follows Israeli Standard IS 5568 (WCAG 2.0 AA), as required by the Technion accessibility statement:
an accessibility bar (text size, high contrast, inverted colours, link underlining, stop animations), skip link,
keyboard navigation, text alternatives and an accessibility statement page. Keep these when making changes.
