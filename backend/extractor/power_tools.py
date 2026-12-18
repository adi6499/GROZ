"""The GROZ Power Tools catalogue (Cordless & Corded, printed December 2026).

Rules 4.1.0 (batch_5_powertools, 18 Dec 2026). The catalogue is a short brochure: after the cover and an introduction,
a divider page opens each section ("POWER TOOLS / CORDLESS", "CORDED / POWER TOOLS"), and every product family is a
numbered chapter ("01" ... "15", a 32 pt number box at the top left). A chapter page prints, as read here:

- the chapter title, 16 pt, one or two lines ("Angle Grinders" / "Heavy Duty", "Demolition Hammer" / "7 Kg");
- an introduction and the features in 8 pt: a bold heading, then its text; "Applications" is a bullet list;
- tables under orange 8 pt headings: ORDERING INFORMATION (one row per CAT NR., the products), SPECIFICATIONS and
  ACCESSORIES INCLUDED (one value for the whole chapter, or one column per CAT NR. under a header of codes),
  CUTTING CAPACITY (columns by profile) and, for the cordless impact wrenches, VARIANTS: one column per torque,
  each with its own picture above it and HIGH / MEDIUM / LOW sub-columns. A bold 8 pt feature heading with a
  7 pt table under it (the heat gun's SETTING I / SETTING II) is read the same way;
- product photos; some carry a CAT NR. in 10 pt under the tool.
A chapter can run on to the next page, which then carries the chapter's model tag at the top right (white 10 pt
text in an orange box, e.g. BIW, DMH-7) and more pictures. The demolition hammers' photos are only on that page.

One record per CAT NR. row of an ORDERING INFORMATION table. Nothing is guessed: a value that is not printed stays
empty, and every picture says where it was printed and why it belongs to the product.
"""

import re
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Sequence, Tuple

import pymupdf

from ..validator.schema import BoundingBox, EditorialReviewNote, ProductRecord

ORANGE = 0xDF4505                   # the orange section headings
WHITE = 0xFFFFFF
CODE = re.compile(r"^[A-Z]{2,5}/[A-Z0-9][A-Z0-9\-/.]*$")
TABLES = ("ORDERING INFORMATION", "SPECIFICATIONS", "ACCESSORIES INCLUDED", "VARIANTS", "CUTTING CAPACITY")
QTY = re.compile(r"^\d+\s*(PC|PCS|PAIR|PAIRS|SET)$", re.I)
BULLET = re.compile(r"^\s*(?:[•·]|\d+\.)\s*")


@dataclass
class Line:
    x0: float
    y0: float
    x1: float
    y1: float
    text: str
    size: float
    bold: bool
    color: int
    lead: str = ""                  # a bold run that starts the line ("Powerful Motor:" in "Powerful Motor: Delivers")
    last: float = 0.0               # (cells) the top of the cell's last line

    @property
    def xc(self) -> float:
        return (self.x0 + self.x1) / 2


@dataclass
class Table:
    name: str
    page: int
    rect: Tuple[float, float, float, float]
    header: List[str] = field(default_factory=list)              # column names (codes, variants, profiles)
    header_x: List[float] = field(default_factory=list)
    rows: List[Tuple[str, List[str]]] = field(default_factory=list)  # (label, value per column or one value)
    sub: List[str] = field(default_factory=list)                 # HIGH / MEDIUM / LOW (VARIANTS)


@dataclass
class Chapter:
    pages: List[int]
    section: Optional[str]
    number: str
    title: str
    title_rect: Tuple[float, float, float, float]
    tag: List[str]
    description: Optional[str]
    features: List[str]
    applications: List[str]
    tables: List[Table]
    orders: List[Dict[str, Any]]                                  # one per CAT NR. row
    pictures: List[Dict[str, Any]]                                # {page, rect, label, variant}


def clean(s: str) -> str:
    return re.sub(r"\s+", " ", s.replace("\t", " ")).strip()


def _is_bold(font: str) -> bool:
    return any(k in font for k in ("Bold", "Heavy", "Black", "Semi"))


def lines_of(page: pymupdf.Page) -> List[Line]:
    out: List[Line] = []
    for b in page.get_text("dict")["blocks"]:
        if b["type"] != 0:
            continue
        for ln in b["lines"]:
            spans = [s for s in ln["spans"] if s["text"].strip()]
            if not spans or abs(ln["dir"][1]) > 0.01:        # slanted text is never read
                continue
            text = clean("".join(s["text"] for s in ln["spans"]))
            s0 = spans[0]
            lead = ""
            if _is_bold(s0["font"]) and len(spans) > 1 and not _is_bold(spans[1]["font"]):
                lead = clean(s0["text"])
            x0, y0, x1, y1 = ln["bbox"]
            out.append(Line(x0, y0, x1, y1, text, round(s0["size"], 1), _is_bold(s0["font"]), s0["color"], lead))
    # the chapter number is printed twice (black, then white on the orange box): keep one
    seen, uniq = set(), []
    for ln in out:
        key = (round(ln.x0), round(ln.y0), ln.text, ln.size)
        if key not in seen:
            seen.add(key)
            uniq.append(ln)
    return uniq


def section_of(page: pymupdf.Page) -> Optional[str]:
    """CORDLESS / CORDED for a section divider page (a few words of large text, no chapter), else None."""
    text = page.get_text().upper()
    if len(text.strip()) > 80:
        return None
    if "CORDLESS" in text:
        return "CORDLESS"
    if "CORDED" in text:
        return "CORDED"
    return None


def chapter_number(lines: Sequence[Line]) -> Optional[Line]:
    return next((ln for ln in lines if ln.size >= 30 and re.fullmatch(r"\d+", ln.text) and ln.y0 < 120), None)


def model_tags(lines: Sequence[Line]) -> List[Line]:
    """The white 10 pt model tags in the orange boxes at the top right (AG-4, BIW, DMH-7 ...)."""
    return [ln for ln in lines if ln.color == WHITE and 9 <= ln.size <= 11 and ln.y0 < 120 and ln.x0 > 400]


def _headings(lines: Sequence[Line]) -> List[Line]:
    """Table headings: the orange section headings named in TABLES, and bold 8 pt feature headings with a 7 pt
    table right under them (the heat gun's settings)."""
    out = [ln for ln in lines if ln.color == ORANGE and ln.text.upper() in TABLES]
    small = [ln for ln in lines if ln.size <= 7.5 and ln.color != WHITE]
    for ln in lines:
        if ln.size == 8.0 and ln.bold and ln.color == 0 and not ln.lead:
            below = [s for s in small if 0 < s.y0 - ln.y1 < 14 and s.x0 > ln.x0 + 20 and s.x0 < ln.x1]
            if below and all(s.bold for s in below) and len(below) >= 2:
                out.append(ln)
    return out


def _bottom(h: Line, heads: Sequence[Line]) -> float:
    """Where a heading's table ends: at the next heading below it in the same column, else at the page footer."""
    below = [g.y0 for g in heads if g is not h and g.y0 > h.y0 + 2 and g.x0 < h.x0 + 100 and g.x1 > h.x0 - 8]
    return min(below + [800])


def _region(h: Line, heads: Sequence[Line], lines: Sequence[Line], page_w: float) -> List[Line]:
    """The 7 pt lines of a heading's table: below it, from its left edge to the next table on the right, until the
    next heading below it or a gap of more than 45 pt (glyph labels under 6.9 pt, such as profile letters, are
    skipped)."""
    bottom = _bottom(h, heads)
    # a table to the right that sits beside this one (it starts above this one's end and ends below its start)
    right = min([g.x0 - 4 for g in heads if g.x0 > h.x0 + 20 and g.y0 < bottom - 1 and _bottom(g, heads) > h.y0]
                + [page_w])
    if h.color != ORANGE:                              # a feature heading's table stays under the heading
        right = min(right, h.x1 + 40)
    cand = sorted((ln for ln in lines if 6.9 <= ln.size <= 7.5 and ln.color != WHITE and ln.y0 > h.y1 - 1
                   and ln.y0 < bottom - 1 and ln.x0 >= h.x0 - 8 and ln.x1 <= right + 2), key=lambda ln: (ln.y0, ln.x0))
    out: List[Line] = []
    last = None                                        # (the VARIANTS pictures sit between heading and table)
    for ln in cand:
        if last is not None and ln.y0 - last > 45:
            break
        out.append(ln)
        last = ln.y1 if last is None else max(last, ln.y1)
    return out


def _cells(lines: Sequence[Line], tol: float = 4.0) -> List[Line]:
    """Lines stacked in one cell (a value and its unit on the next line, e.g. "0-2800" / "RPM") joined, by x."""
    cells: List[Line] = []
    for ln in sorted(lines, key=lambda l: (l.y0, l.x0)):
        hit = next((c for c in cells if abs(c.x0 - ln.x0) <= tol and 0 < ln.y0 - c.last < 12), None)
        if hit:
            sep = "; " if re.match(r"^[A-Z][a-z]+:", ln.text) else " "   # "Input: ..." / "Output: ..."
            hit.text = clean(hit.text + sep + ln.text)
            hit.y1 = ln.y1
            hit.last = ln.y0
            hit.x1 = max(hit.x1, ln.x1)
        else:
            cells.append(Line(ln.x0, ln.y0, ln.x1, ln.y1, ln.text, ln.size, ln.bold, ln.color, last=ln.y0))
    return sorted(cells, key=lambda c: c.x0)


def _column(x: float, centres: Sequence[float]) -> int:
    bounds = [(a + b) / 2 for a, b in zip(centres, centres[1:])]
    return sum(1 for b in bounds if x > b)


def read_table(name: str, page: int, region: Sequence[Line]) -> Table:
    """A table of labels at the left and values to the right (SPECIFICATIONS, ACCESSORIES INCLUDED, VARIANTS,
    CUTTING CAPACITY ...). Its columns come from a header line above the first label (codes or variant names),
    or from a first row whose values are all bold (PROFILE | ROUND | SQUARE ...)."""
    t = Table(name, page, (min(l.x0 for l in region), min(l.y0 for l in region),
                           max(l.x1 for l in region), max(l.y1 for l in region)) if region else (0, 0, 0, 0))
    if not region:
        return t
    label_x = min(l.x0 for l in region)
    labels = [l for l in region if l.x0 <= label_x + 3]
    rows: List[List[Line]] = []                        # label lines of each row (a label can take two lines)
    for l in labels:
        if rows and l.y0 - rows[-1][-1].y0 < 11 and abs(l.size - rows[-1][-1].size) < 0.2:
            rows[-1].append(l)
        else:
            rows.append([l])
    header = [l for l in region if l.y1 < rows[0][0].y0 + 1 and l not in labels] if rows else []
    values = [l for l in region if l not in labels and l not in header]
    bands = []
    for i, r in enumerate(rows):
        top = r[0].y0 - 3
        nxt = rows[i + 1][0].y0 - 3 if i + 1 < len(rows) else 1e9
        bands.append((top, nxt, clean(" ".join(x.text for x in r)), [v for v in values if top <= (v.y0 + v.y1) / 2 < nxt]))
    if not header and bands and len(bands[0][3]) >= 2 and all(v.bold for v in bands[0][3]):
        header, bands = bands[0][3], bands[1:]           # e.g. PROFILE | ROUND | SQUARE | RECTANGULAR | ANGLE
    head_cells = _cells(header)
    t.header = [c.text for c in head_cells]
    t.header_x = [c.xc for c in head_cells]
    for _, _, label, vals in bands:
        cells = _cells(vals)
        if label.upper() == "MODE" and t.header:
            t.sub = [c.text for c in cells[: max(1, len(cells) // len(t.header))]]
            continue
        if t.header:
            cols: List[List[str]] = [[] for _ in t.header]
            for c in cells:
                cols[_column(c.xc, t.header_x)].append(c.text)
            t.rows.append((label, [_join(col, t.sub) for col in cols]))
        else:
            t.rows.append((label, [_join([c.text for c in cells], [])]))
    return t


def _name(s: str) -> str:
    """A printed column name in sentence case, roman numerals and codes kept: "SETTING II" -> "Setting II"."""
    words = clean(s).split(" ")
    out = [w if re.fullmatch(r"[IVX]{1,4}|.*\d.*", w) else w.lower() for w in words]
    t = " ".join(out)
    return t[:1].upper() + t[1:]


def _join(cells: Sequence[str], sub: Sequence[str]) -> str:
    if sub and len(cells) == len(sub) and len(cells) > 1:
        return ", ".join(f"{_name(s)} {c}" for s, c in zip(sub, cells))
    return ", ".join(cells)


def read_orders(page: int, region: Sequence[Line]) -> Tuple[List[str], List[Dict[str, Any]]]:
    """ORDERING INFORMATION: (column names, one row per CAT NR.: code, values by column name, group, rect).
    Column names are the header words over each column ("POWER (WATT)"); a word over two columns ("DISC SIZE" over
    "(INCH)" and "(MM)") names both. A bold line in the code column without a code is a group heading
    ("400 NM TORQUE - 1/2" DRIVE") for the rows under it."""
    codes = [l for l in region if CODE.match(l.text)]
    if not codes:
        return [], []
    code_x = min(c.x0 for c in codes)
    first = min(c.y0 for c in codes)
    groups = [l for l in region if abs(l.x0 - code_x) <= 3 and l.bold and not CODE.match(l.text)]
    top = min([first] + [g.y0 for g in groups])
    header = [l for l in region if l.y1 <= top + 1]
    rows = []
    for c in sorted(codes, key=lambda l: l.y0):
        cells = sorted((l for l in region if l is not c and abs(l.y0 - c.y0) < 3 and l.x0 > c.x1), key=lambda l: l.x0)
        rows.append((c, cells))
    centres: List[float] = []
    for _, cells in rows:
        for l in cells:
            if not any(abs(l.xc - x) < 10 for x in centres):
                centres.append(l.xc)
    centres.sort()
    names = []
    for x in centres:
        own = [h for h in header if h.x0 - 3 <= x <= h.x1 + 3]
        names.append(own)
    for h in header:                                   # a word over two columns names both
        if h.x1 < code_x + 60 and h.x0 < min(centres or [1e9]) - 15:
            continue                                   # CAT NR.
        if not any(h.x0 - 3 <= x <= h.x1 + 3 for x in centres):
            for i, x in enumerate(centres):
                if abs(x - h.xc) <= 30 and not any(abs(o.y0 - h.y0) < 2 for o in names[i]):
                    names[i].append(h)
    cols = [clean(" ".join(h.text for h in sorted(ws, key=lambda w: (w.y0, w.x0)))) for ws in names]
    out = []
    for c, cells in rows:
        vals: Dict[str, str] = {}
        for l in cells:
            i = min(range(len(centres)), key=lambda k: abs(centres[k] - l.xc))
            vals[cols[i]] = clean((vals.get(cols[i], "") + " " + l.text))
        group = max((g for g in groups if g.y0 < c.y0), key=lambda g: g.y0, default=None)
        out.append({"code": c.text, "values": vals, "group": group.text if group else None, "page": page,
                    "rect": (c.x0, c.y0, max([c.x1] + [l.x1 for l in cells]), c.y1),
                    "row_text": clean(" ".join([c.text] + [l.text for l in cells]))})
    return cols, out


def _paragraphs(lines: Sequence[Line]) -> List[List[Line]]:
    """The 8 pt body text in reading order (left column, then right), split at blank space and at bold headings."""
    body = [l for l in lines if l.size == 8.0 and l.color == 0]
    if not body:
        return []
    xs = sorted({round(l.x0) for l in body})
    starts: List[int] = []
    for x in xs:
        if not starts or x - starts[-1] > 60:
            starts.append(x)
    paras: List[List[Line]] = []
    for i, s in enumerate(starts):
        nxt = starts[i + 1] if i + 1 < len(starts) else 1e9
        col = sorted((l for l in body if s - 1 <= l.x0 < nxt - 1), key=lambda l: l.y0)
        cur: List[Line] = []
        for l in col:
            new = (not cur or l.y0 - cur[-1].y0 > 14
                   or (l.bold and not l.lead and not cur[-1].bold)
                   or (l.lead and cur and not cur[-1].bold))
            if new and cur:
                paras.append(cur)
                cur = []
            cur.append(l)
        if cur:
            paras.append(cur)
    return paras


def _is_item(t: str) -> bool:
    """A line that starts a list item: a bullet, or a number and a dot ("2." can stand alone on its line)."""
    t = t.lstrip()
    return t[:1] in "•·" or bool(re.match(r"^\d+\.(\s|$)", t))


def _glue(a: str, b: str) -> str:
    """Two printed lines as one text; a word broken at a hyphen ("trouble-" / "free") is joined again."""
    if not a:
        return clean(b)
    if re.search(r"[A-Za-z]-$", a.rstrip()) and b.strip()[:1].islower():
        return a.rstrip() + clean(b)
    return clean(a + " " + b)


def _bullets(ls: Sequence[Line]) -> List[str]:
    items: List[str] = []
    for l in ls:
        if _is_item(l.text):
            items.append(BULLET.sub("", l.text))
        elif items:
            items[-1] = _glue(items[-1], l.text)
        else:
            items.append(l.text)
    return [clean(i) for i in items if clean(i)]


def body_text(lines: Sequence[Line], skip: Sequence[Tuple[float, float, float, float]]) -> Tuple[Optional[str], List[str], List[str]]:
    """(introduction, features, applications). Feature = its bold heading and text ("Powerful Motor: Delivers ...");
    a heading that names a table (the heat gun's settings) is left out; skip = table areas."""
    keep = [l for l in lines if not any(r[0] - 2 <= l.x0 <= r[2] + 2 and r[1] - 2 <= l.y0 <= r[3] + 2 for r in skip)]
    intro, features, apps = [], [], []
    for p in _paragraphs(keep):
        head_lines = [l for l in p if l.bold and not l.lead]
        if p[0].lead:
            head = p[0].lead.rstrip(":")
            rest = [clean(p[0].text[len(p[0].lead):])] + [l.text for l in p[1:]]
        elif head_lines and p[0].bold:
            n = next((i for i, l in enumerate(p) if not l.bold), len(p))
            head = clean(" ".join(l.text for l in p[:n])).rstrip(":")
            rest = [l.text for l in p[n:]]
        else:
            head, rest = None, [l.text for l in p]
        if head and head.lower().startswith("applications"):
            apps += _bullets([l for l in p if not (l.bold and not l.lead)])
            continue
        if any(_is_item(t) for t in rest):
            items = _bullets([Line(0, 0, 0, 0, t, 8, False, 0) for t in rest if t])
            text = "; ".join(items)
        else:
            text = ""
            for t in rest:
                text = _glue(text, t)
        text = re.sub(r"^\d+\.\s+", "", text)           # "1. Low Speed Mode: ..." (a numbered panel)
        if head is None:
            if not features and not intro:
                intro.append(text)
            else:
                features.append(text)
        elif text:
            features.append(f"{head}: {text}")
        else:
            features.append(head)
    return (clean(" ".join(intro)) or None), [f for f in features if f], apps


def _pictures(doc: pymupdf.Document, pno: int, lines: Sequence[Line]) -> List[Dict[str, Any]]:
    """The photos on a page (at least 40 pt on both sides and 4000 pt2), each with the CAT NR. printed in 10 pt
    inside its lower part, if any. cutout: the photo has a soft mask (a tool cut out of its background); the
    photos of people at work are plain rectangles."""
    page = doc[pno - 1]
    labels = [l for l in lines if 9.5 <= l.size <= 10.5 and l.color == 0 and CODE.match(l.text)]
    out = []
    for info in page.get_images():
        for r in page.get_image_rects(info[0]):
            vis = r & page.rect
            if vis.is_empty or vis.width < 40 or vis.height < 40 or vis.width * vis.height < 4000:
                continue
            lab = [l.text for l in labels if r.x0 - 2 <= l.xc <= r.x1 + 2 and r.y0 + r.height * 0.5 <= l.y0 <= r.y1 + 12]
            if any(all(abs(a - b) < 1 for a, b in zip(o["rect"], (r.x0, r.y0, r.x1, r.y1))) for o in out):
                continue                               # the same picture placed twice on the same spot
            out.append({"page": pno, "rect": (r.x0, r.y0, r.x1, r.y1), "area": vis.width * vis.height,
                        "label": lab[0] if len(lab) == 1 else None, "cutout": bool(info[1])})
    return out


def _segments(code: str) -> List[str]:
    return code.split("/")


def read_catalogue(doc: pymupdf.Document, pages: Optional[Sequence[int]] = None) -> List[Chapter]:
    pages = list(pages) if pages else list(range(1, len(doc) + 1))
    chapters: List[Chapter] = []
    section = None
    open_ch: Optional[Dict[str, Any]] = None
    groups: List[Dict[str, Any]] = []
    for pno in pages:
        page = doc[pno - 1]
        sec = section_of(page)
        if sec:
            section = sec
            open_ch = None
            continue
        lines = lines_of(page)
        num = chapter_number(lines)
        tags = model_tags(lines)
        if num:
            open_ch = {"pages": [pno], "section": section, "number": num.text, "lines": {pno: lines}}
            groups.append(open_ch)
        elif open_ch and tags:
            open_ch["pages"].append(pno)
            open_ch["lines"][pno] = lines
        else:
            open_ch = None
    for g in groups:
        chapters.append(_chapter(doc, g))
    return chapters


def _chapter(doc: pymupdf.Document, g: Dict[str, Any]) -> Chapter:
    first = g["pages"][0]
    lines0 = g["lines"][first]
    titles = sorted((l for l in lines0 if l.size >= 15 and l.size < 30 and l.y0 < 130), key=lambda l: l.y0)
    title = clean(" ".join(l.text for l in titles))
    trect = (min(l.x0 for l in titles), min(l.y0 for l in titles), max(l.x1 for l in titles), max(l.y1 for l in titles)) \
        if titles else (0, 0, 0, 0)
    tags: List[str] = []
    tables: List[Table] = []
    orders: List[Dict[str, Any]] = []
    order_cols: List[str] = []
    pictures: List[Dict[str, Any]] = []
    skip: List[Tuple[float, float, float, float]] = []
    for pno in g["pages"]:
        lines = g["lines"][pno]
        tags += [t.text for t in model_tags(lines)]
        heads = _headings(lines)
        w = doc[pno - 1].rect.width
        for h in heads:
            region = _region(h, heads, lines, w)
            if h.text.upper() == "ORDERING INFORMATION":
                cols, rows = read_orders(pno, region)
                order_cols += [c for c in cols if c not in order_cols]
                orders += rows
            else:
                tables.append(read_table(h.text.upper() if h.color == ORANGE else h.text, pno, region))
            if region and pno == first:
                skip.append((min(l.x0 for l in region), min(l.y0 for l in region),
                             max(l.x1 for l in region), max(l.y1 for l in region)))
            if h.color != ORANGE and pno == first:
                skip.append((h.x0, h.y0, h.x1, h.y1))
        pictures += _pictures(doc, pno, lines)
    desc, feats, apps = body_text(lines0, skip)
    return Chapter(g["pages"], g["section"], g["number"], title, trect, tags, desc, feats, apps, tables, orders, pictures)


# ------------------------------------------------------------------------------------------------- records

def _key(label: str) -> str:
    return re.sub(r"\s+", "_", clean(label))


def _accessory(label: str, value: str) -> str:
    parts = [p.strip() for p in value.split(",") if p.strip()]
    qty = [p for p in parts if QTY.match(p)]
    size = [p for p in parts if not QTY.match(p)]
    name = clean(label)
    name = name[:1] + name[1:].lower() if name.isupper() else name
    out = " ".join([name] + size)
    return f"{out} ({', '.join(qty).lower()})" if qty else out


def _variant_of(order: Dict[str, Any], variants: Optional[Table]) -> Optional[int]:
    """The VARIANTS column of an ordering row: the column whose name starts with the same torque as the row's group
    heading ("400 NM ( X-RANGE)" and "400 NM TORQUE - 1/2" DRIVE") and, if printed, the same drive size."""
    if not variants or not order.get("group"):
        return None
    m = re.match(r"\s*(\d+)\s*NM", order["group"], re.I)
    drive = re.search(r'(\d+/\d+)"', order["group"])
    if not m:
        return None
    drive_row = next((vals for label, vals in variants.rows if label.upper().startswith("DRIVE SIZE")), None)
    hits = [i for i, name in enumerate(variants.header) if re.match(rf"\s*{m.group(1)}\s*NM", name, re.I)
            and (not drive or not drive_row or drive.group(1) in drive_row[i])]
    return hits[0] if len(hits) == 1 else None


def _specs_for(code: str, vcol: Optional[int], ch: Chapter) -> Tuple[Dict[str, Any], List[str]]:
    """The product's specifications from the chapter's tables, and its accessories."""
    specs: Dict[str, Any] = {}
    acc: List[str] = []
    for t in ch.tables:
        per_code = bool(t.header) and all(CODE.match(h) for h in t.header)
        if per_code and code not in t.header:
            continue
        for label, vals in t.rows:
            if t.name == "VARIANTS":
                if vcol is None or vcol >= len(vals):
                    continue
                value = vals[vcol]
            elif per_code:
                value = vals[t.header.index(code)] if t.header.index(code) < len(vals) else ""
            elif t.header:                              # named columns: "Round 130 mm, Square 120 mm x 120 mm, ..."
                value = ", ".join(f"{_name(h)} {v}" for h, v in zip(t.header, vals) if v)
            else:
                value = vals[0] if vals else ""
            if not value or value.strip() in ("—", "–", "-"):    # a dash: not included with this model
                continue
            if t.name == "ACCESSORIES INCLUDED":
                acc.append(_accessory(label, value))
                continue
            key = _key(label)
            if t.name == "CUTTING CAPACITY":
                key = _key("CUTTING CAPACITY " + label)
            specs[key] = value
    return specs, acc


def _picture_for(o: Dict[str, Any], vcol: Optional[int], ch: Chapter, variants: Optional[Table]) -> Optional[Tuple[Dict[str, Any], str, str]]:
    """(picture, association, evidence) for an ordering row, in this order:
    a. a photo labelled with the row's own CAT NR.: direct_product;
    b. (VARIANTS) the picture printed above the row's variant column: product_family;
    c. a photo labelled with a code of the same chapter that differs from this one in one part only (the same
       tool with another motor power or size), preferring one with the same last-but-one part (switch type);
    d. the largest cut-out photo of the chapter (a tool without background; photos of people at work are left
       out), when the chapter prints no labelled photo and that photo is clearly the largest: product_family (the
       demolition hammers' photos are on the page after the chapter page)."""
    code = o["code"]
    pics = ch.pictures
    own = [p for p in pics if p["label"] == code]
    if own:
        p = own[0]
        return p, "direct_product", f"the photo labelled {code} on page {p['page']}"
    if vcol is not None and variants is not None:
        x0, y0 = variants.rect[0], variants.rect[1]
        above = [p for p in pics if p["page"] == variants.page and p["rect"][3] <= y0 + 2 and p["rect"][1] > y0 - 160
                 and _column((p["rect"][0] + p["rect"][2]) / 2, variants.header_x) == vcol]
        if len(above) == 1:
            p = above[0]
            return (p, "product_family", f"the picture printed above the \"{variants.header[vcol]}\" column of the VARIANTS "
                                         f"table on page {p['page']}, the variant this product belongs to ({o['group']})")
    labelled = [p for p in pics if p["label"]]
    if labelled:
        seg = _segments(code)
        def score(p):
            s = _segments(p["label"])
            if len(s) != len(seg):
                return -1
            same = sum(a == b for a, b in zip(s, seg))
            return same * 2 + (1 if len(s) > 2 and s[-2] == seg[-2] else 0)
        best = max(labelled, key=score)
        s = _segments(best["label"])
        if score(best) > 0 and len(s) == len(seg) and (len(s) <= 2 or s[-2] == seg[-2]):
            diff = [f"{a} instead of {b}" for a, b in zip(seg, s) if a != b]
            return (best, "product_family", f"the photo labelled {best['label']} on page {best['page']}: the same tool "
                                            f"(the code differs only in {', '.join(diff)})")
    if not labelled:
        photos = sorted((p for p in pics if p["cutout"]), key=lambda p: -p["area"])
        if photos and (len(photos) == 1 or photos[0]["area"] >= 1.3 * photos[1]["area"]):
            p = photos[0]
            where = ("on the chapter page" if p["page"] == ch.pages[0]
                     else f"on the page after the chapter page, which carries the model tag {', '.join(ch.tag)}")
            return (p, "product_family", f"the largest cut-out photo of chapter {ch.number} \"{ch.title}\", page {p['page']} "
                                         f"({where}); the chapter's ordering table lists this product")
    return None


def records(doc: pymupdf.Document, pdf: str, extractor, pages: Optional[Sequence[int]] = None) -> List[ProductRecord]:
    out: List[ProductRecord] = []
    saved: Dict[Tuple[int, Tuple[float, ...]], Any] = {}
    for ch in read_catalogue(doc, pages):
        variants = next((t for t in ch.tables if t.name == "VARIANTS"), None)
        for o in ch.orders:
            vcol = _variant_of(o, variants)
            specs, acc = _specs_for(o["code"], vcol, ch)
            for k, v in o["values"].items():
                specs[_key(k)] = v
            if o["group"]:
                specs["variant_label"] = o["group"]
            if acc:
                specs["accessories_included"] = "; ".join(acc)
            if ch.applications:
                specs["applications"] = "; ".join(ch.applications)
            if ch.section:
                specs["catalogue_section"] = ch.section
            if o["page"] != ch.pages[0]:               # the title is on the chapter page, the row on the next page
                specs["title_page"] = ch.pages[0]
            images = []
            pic = _picture_for(o, vcol, ch, variants)
            if pic:
                p, assoc, evidence = pic
                key = (p["page"], tuple(round(v, 1) for v in p["rect"]))
                if key not in saved:
                    cands = extractor.extract_page_product_images(doc[p["page"] - 1], pdf, p["page"], min_side=40,
                                                                  min_area=4000, only=[p["rect"]])
                    saved[key] = cands[0] if cands else None
                if saved[key] is not None:
                    images.append(extractor.make_ref(saved[key], assoc, evidence, 0.95 if assoc == "direct_product" else 0.85))
            page = doc[o["page"] - 1]
            x0, y0, x1, y1 = o["rect"]
            complete = bool(ch.title and o["values"] and images)
            out.append(ProductRecord(
                product_name=o["code"],
                cat_nr=o["code"],
                ord_nr=None,
                sub_title=ch.title or None,
                description=ch.description,
                features=ch.features,
                specifications=specs,
                source_pdf=pdf,
                physical_page_number=o["page"],
                catalog_page_label=str(o["page"]),
                bounding_box=BoundingBox(x0=round(x0, 2), y0=round(y0, 2), x1=round(x1, 2), y1=round(y1, 2),
                                         page_width=round(page.rect.width, 2), page_height=round(page.rect.height, 2)),
                extraction_method="native_pdf",
                confidence=0.9 if complete else 0.6,
                verification_status="unverified" if complete else "needs_review",
                images=images,
                editorial_notes=[EditorialReviewNote(
                    field_name="ord_nr", published_value="[Not printed]",
                    suspected_issue="The Power Tools catalogue prints no ORD NR. (order number): the product is "
                                    "identified by its CAT NR.",
                    suggested_correction=None,
                    source_page_reference=f"{pdf} Physical Page {o['page']}, ORDERING INFORMATION row {o['code']}",
                    review_status="pending_review")],
                raw_text_snippet=" / ".join(x for x in (ch.section, f"{ch.number} {ch.title}", o["group"]) if x),
                source_row_text=o["row_text"],
            ))
    return out
