"""Weekly citation update for the Publications page.

Reads the publication list from index.html, looks each paper up in OpenAlex
(free, open scholarly index) by title, keeps a match only when the title is
essentially identical and an author named Zinger is listed, and writes
citations.json: per-paper citation counts (and DOIs), plus the update date.
Run by .github/workflows/citations.yml every Monday.
"""
import ast, datetime, difflib, json, re, time, urllib.parse, urllib.request


def norm(t):
    return re.sub(r"[^a-z0-9]+", " ", t.lower()).strip()


def load_pubs():
    html = open("index.html", encoding="utf-8").read()
    a = html.index("const pubs=[")
    b = html.index("\n];", a)
    rows = []
    for line in html[a:b].splitlines()[1:]:
        line = line.strip().rstrip(",")
        if line.startswith("["):
            rows.append(ast.literal_eval(line))
    return rows


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "zingerlab-website-citations"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def lookup(title):
    q = urllib.parse.quote(re.sub(r"[,:|]", " ", title))
    url = (f"https://api.openalex.org/works?filter=title.search:{q}"
           f"&per-page=10&select=id,doi,display_name,cited_by_count,authorships,open_access,primary_location,best_oa_location")
    best = None
    for w in get(url).get("results", []):
        names = " ".join((a.get("author") or {}).get("display_name", "") for a in w.get("authorships", []))
        if "zinger" not in names.lower():
            continue
        score = difflib.SequenceMatcher(None, norm(title), norm(w.get("display_name") or "")).ratio()
        if score >= 0.9:
            # the same paper can be indexed twice (preprint + journal): keep the higher count
            if not best or w["cited_by_count"] > best["cited_by_count"]:
                best = w
    return best


def main():
    try:
        old = json.load(open("citations.json"))
    except Exception:
        old = {"papers": {}}
    papers = {}
    for p in load_pubs():
        title = p[1]
        try:
            w = lookup(title)
        except Exception as e:  # keep last week's value if the lookup fails
            print("lookup failed:", title[:60], e)
            w = None
        if w:
            doi = (w.get("doi") or "").replace("https://doi.org/", "")
            oa = w.get("open_access") or {}
            loc = w.get("primary_location") or {}
            best = w.get("best_oa_location") or {}
            papers[title] = {"cites": w["cited_by_count"], "doi": doi,
                             "oa_status": oa.get("oa_status"),
                             "license": loc.get("license"),
                             "version": loc.get("version"),
                             "oa_url": oa.get("oa_url"),
                             "oa_version": best.get("version"),
                             "oa_license": best.get("license")}
            print(f"{w['cited_by_count']:5d}  {title[:70]}")
        elif title in old.get("papers", {}):
            papers[title] = old["papers"][title]
            print("  (kept)", title[:70])
        else:
            print("  (no match)", title[:70])
        time.sleep(0.3)
    out = {"updated": datetime.date.today().isoformat(), "source": "OpenAlex", "papers": papers}
    json.dump(out, open("citations.json", "w"), indent=1, ensure_ascii=False)
    print("total", sum(v["cites"] for v in papers.values()), "matched", len(papers))


if __name__ == "__main__":
    main()
