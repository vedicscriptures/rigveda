"""Rebuild the ten mandala files from two pinned Sanskrit Wikisource revisions."""

import json
import re
from itertools import groupby
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen


OUTPUT = Path(__file__).resolve().parents[1] / "mandalas"
PARTS = (
    ("ऋग्वेदः/संहिता/सस्वरपाठः/१-५", 363001, range(1, 6)),
    ("ऋग्वेदः/संहिता/सस्वरपाठः/६-१०", 39391, range(6, 11)),
)
# Counts in the two referenced revisions, by mandala (suktas, mantras).
COUNTS = ((191, 2006), (43, 429), (62, 617), (58, 589), (87, 727),
          (75, 765), (104, 841), (103, 1716), (114, 1108), (191, 1754))
LINE = re.compile(r"([0-9]+)\.([0-9]+)\.([0-9]+)([a-z]*)\s+(.+)")


def fetch_wikitext(title, revision_id):
    query = urlencode({
        "action": "query", "prop": "revisions", "revids": revision_id,
        "rvprop": "ids|content", "rvslots": "main", "format": "json", "formatversion": 2,
    })
    request = Request("https://sa.wikisource.org/w/api.php?" + query, headers={
        "User-Agent": "VedicScriptures/1.0 (https://github.com/vedicscriptures/rigveda; vedic.scriptures@outlook.com)"
    })
    with urlopen(request, timeout=90) as response:
        page, = json.load(response)["query"]["pages"]
    revision, = page["revisions"]
    if page["title"] != title or revision["revid"] != revision_id:
        raise ValueError(f"Unexpected page for revision {revision_id}")
    return revision["slots"]["main"]["content"]


def verse_lines(wikitext):
    block = wikitext.strip()
    if not block.startswith("<pre>"):
        raise ValueError("Expected a transcription block")
    # Revision 363001 ends at the final mantra without a closing pre tag.
    block = block.removeprefix("<pre>").removesuffix("</pre>")
    previous = None
    for line in block.splitlines():
        if not line.strip():
            continue
        match = LINE.fullmatch(line.strip())
        if not match:
            raise ValueError(f"Unrecognized source line: {line!r}")
        address = tuple(map(int, match.group(1, 2, 3)))
        key = (*address, match[4])
        if previous is not None and key <= previous:
            raise ValueError(f"Duplicate or out-of-order source line: {key}")
        previous = key
        yield address, match[5]


def import_part(title, revision_id, numbers):
    wikitext = fetch_wikitext(title, revision_id)
    source = {
        "title": title, "attribution": "Sanskrit Wikisource contributors",
        "revision_id": revision_id, "url": f"https://sa.wikisource.org/w/index.php?oldid={revision_id}",
        "license": "CC BY-SA 4.0", "license_url": "https://creativecommons.org/licenses/by-sa/4.0/",
        "changes": "Source line identifiers replaced with numeric JSON addresses. Lines of each mantra joined with newlines.",
    }
    books = {}
    for address, rows in groupby(verse_lines(wikitext), key=lambda row: row[0]):
        mandala, sukta, mantra = address
        hymns = books.setdefault(mandala, {})
        verses = hymns.setdefault(sukta, [])
        if mantra != len(verses) + 1:
            raise ValueError(f"Unexpected mantra number at {address}")
        verses.append({"number": mantra, "text": "\n".join(text for _, text in rows)})
    if list(books) != list(numbers):
        raise ValueError(f"Missing or unexpected mandala in revision {revision_id}")

    for number, hymns in books.items():
        sukta_count, mantra_count = COUNTS[number - 1]
        if list(hymns) != list(range(1, sukta_count + 1)) or sum(map(len, hymns.values())) != mantra_count:
            raise ValueError(f"Incomplete mandala {number}")
        yield {
            "number": number, "sukta_count": sukta_count, "mantra_count": mantra_count,
            "source": source,
            "suktas": [{"number": hymn, "mantras": verses} for hymn, verses in hymns.items()],
        }


def preserve_readings(book, previous):
    mantras = {(hymn["number"], mantra["number"]): mantra
               for hymn in book["suktas"] for mantra in hymn["mantras"]}
    for hymn in previous["suktas"]:
        for old in hymn["mantras"]:
            address = hymn["number"], old["number"]
            current = mantras.get(address)
            if current is None or current["text"] != old["text"]:
                if "translations" in old:
                    raise ValueError(f"Review translations for {book['number']}.{address[0]}.{address[1]}")
                continue
            for field in ("iast", "translations"):
                if field in old:
                    current[field] = old[field]


if __name__ == "__main__":
    books = [book for part in PARTS for book in import_part(*part)]
    OUTPUT.mkdir(exist_ok=True)
    for book in books:
        path = OUTPUT / f"{book['number']:02d}.json"
        if path.exists():
            preserve_readings(book, json.loads(path.read_text(encoding="utf-8")))
    for book in books:
        path = OUTPUT / f"{book['number']:02d}.json"
        path.write_text(json.dumps(book, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {len(books)} mandalas to {OUTPUT}")
