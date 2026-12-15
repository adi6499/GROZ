"""The GROZ Industrial Price List 2026 (revised MRP, Aug 2026): prices, and the products the catalogues lack.

Rules 4.0.0 (batch_4_pricelist, 14 Dec 2026). Every product page (physical pages 4-40) prints one table under a
dark header band: CAT NR. | DESCRIPTION / SIZE | HSN CODE | GST RATE | MRP (Rs) | MOQ. Its parts, as printed:

- an orange chapter label (10 pt bold, e.g. LED WORKLIGHTS) and black section headings (9 pt bold at the left
  edge, e.g. CORDLESS TOOLS), which carry over to the following pages;
- product headings (8 pt bold, or 9 pt, e.g. IMPACT WRENCHES) and group headings (7 pt bold, e.g. MAX TORQUE :
  400 NM or 1/2" HEX IMPACT SOCKETS) in the CAT NR. column, each followed by its description lines;
- one line per product: the CAT NR. at the left, its description (one or more lines), the 8-digit HSN code,
  the GST rate, the MRP (rupees, inclusive of all taxes, as the last page says) and the minimum order;
- a picture column on the left, one picture beside each heading's or group's rows (none beside spares).

A product line is a line that prints an HSN code in the HSN column; every one of them is read (a test checks
that the page holds no other 8-digit number). Nothing is guessed: a value that is not printed stays empty.
The page also carries the dealer's name as a diagonal watermark; slanted text is never read.
"""

import re
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Sequence, Tuple

import pymupdf

from ..validator.schema import BoundingBox, EditorialReviewNote, ProductRecord

MONEY = re.compile(r"^\d{1,3}(?:,\d{2,3})*\.\d{2}$|^\d+\.\d{2}$")
HSN = re.compile(r"^\d{8}$")
GST = re.compile(r"^\d{1,2}%$")
CHAPTER_COLOUR = 0xE04403          # the orange chapter labels
PICTURE_COLUMN_X1 = 150            # pictures printed left of the CAT NR. column
FOOTER_Y = 790                     # page number and web address
SPARES = "SPARES"


@dataclass
class Span:
    x0: float
    y0: float
    x1: float
    y1: float
    text: str
    size: float
    bold: bool
    colour: int


@dataclass
class Line:
    y0: float
    y1: float
    spans: List[Span]

    def text(self, lo: float = -1, hi: float = 1e9) -> str:
        return clean(" ".join(s.text for s in sorted(self.spans, key=lambda s: s.x0) if lo <= s.x0 < hi))


@dataclass
class PriceRow:
    """One product line of the price list, with what is printed around it."""
    cat_nr: str
    mrp: Optional[float]
    mrp_printed: str
    moq: Optional[int]
    hsn: Optional[str]
    gst: Optional[str]
    page: int
    chapter: Optional[str]
    section: Optional[str]
    heading: Optional[str]            # the product heading above the row (8 pt), if any
    group: Optional[str]              # the group heading above the row (7 pt), if any
    spares_of: Optional[str]          # under a SPARES heading: the heading the spares belong to
    features: List[str]               # the description lines printed under the heading and the group
    description: str                  # the row's own DESCRIPTION / SIZE text
    row_text: str                     # every word of the row, as printed, in reading order
    rect: Tuple[float, float, float, float]
    band: Tuple[float, float]         # the vertical extent of the row's heading or group block on the page
    heading_band: Tuple[float, float] = (0, 0)  # ... and of its heading's whole block (all its groups) on the page
    picture: Optional[Dict[str, Any]] = None   # {"xref", "rect", "evidence", "page"}
    new: bool = False                 # a red NEW! tag is printed on the row's heading
    continued: bool = False           # the row's heading or group block began on an earlier page
    heading_page: int = 0             # the page its heading is printed on (an earlier page when the block runs on)
    group_page: int = 0               # ... and its group heading


CONTROL = re.compile(r"[\x00-\x08\x0b-\x1f\x7f]")


def clean(s: str) -> str:
    """Whitespace collapsed; invisible control characters dropped (the PDF's fonts map some list markers to them,
    e.g. U+0007 before "Electric DEF Pump" on page 37: nothing printed is lost)."""
    s = CONTROL.sub("", s.replace("\t", " "))
    s = s.replace(" ", " ")
    return re.sub(r"\s+", " ", s).strip()


def spans(page: pymupdf.Page) -> List[Span]:
    out = []
    for b in page.get_text("dict")["blocks"]:
        for l in b.get("lines", []):
            if abs(l["dir"][0] - 1) > 1e-3 or abs(l["dir"][1]) > 1e-3:
                continue  # the slanted watermark
            for s in l["spans"]:
                if not s["text"].strip():
                    continue
                x0, y0, x1, y1 = s["bbox"]
                out.append(Span(x0, y0, x1, y1, s["text"], round(s["size"], 1), "Bold" in s["font"], s["color"]))
    return out


def lines(ss: Sequence[Span], tol: float = 2.5) -> List[Line]:
    out: List[Line] = []
    for s in sorted(ss, key=lambda s: (s.y0, s.x0)):
        if out and abs(s.y0 - out[-1].y0) <= tol:
            out[-1].spans.append(s)
            out[-1].y1 = max(out[-1].y1, s.y1)
        else:
            out.append(Line(s.y0, s.y1, [s]))
    return out


@dataclass
class Columns:
    top: float          # bottom of the header band
    desc_x: float       # where the DESCRIPTION / SIZE column starts
    hsn_x: float        # where the HSN CODE column starts
    centres: Dict[str, float]


def columns(ss: Sequence[Span]) -> Optional[Columns]:
    head = {s.text.strip(): s for s in ss if s.colour == 0xFFFFFF}
    need = ("CAT NR.", "DESCRIPTION / SIZE", "HSN CODE", "MRP", "MOQ.")
    if not all(k in head for k in need):
        return None
    gst = next((s for k, s in head.items() if k.startswith("GST")), None)
    centre = lambda s: (s.x0 + s.x1) / 2
    return Columns(
        top=max(s.y1 for s in head.values()) + 1.5,
        desc_x=head["DESCRIPTION / SIZE"].x0 - 40,
        hsn_x=head["HSN CODE"].x0 - 10,
        centres={"hsn": centre(head["HSN CODE"]), "gst": centre(gst) if gst else 434.0, "mrp": centre(head["MRP"]),
                 "moq": centre(head["MOQ."])},
    )


def column_of(s: Span, cols: Columns) -> str:
    """Which column a word right of the description belongs to: the nearest column centre."""
    c = (s.x0 + s.x1) / 2
    return min(cols.centres, key=lambda k: abs(cols.centres[k] - c))


@dataclass
class State:
    """What carries over from one page to the next."""
    chapter: Optional[str] = None
    section: Optional[str] = None
    heading: Optional[str] = None
    heading_new: bool = False
    heading_page: int = 0
    group: Optional[str] = None
    group_page: int = 0
    last_product_heading: Optional[str] = None
    heading_features: List[str] = field(default_factory=list)
    group_features: List[str] = field(default_factory=list)
    ungrouped_rows: bool = False  # the current heading printed rows directly under it (no group)


def _join_features(rows: List[str]) -> List[str]:
    """Description lines; a line that starts in lower case continues the sentence above it."""
    out: List[str] = []
    for t in rows:
        if out and t[:1].islower():
            out[-1] = f"{out[-1]} {t}"
        else:
            out.append(t)
    return out


def _description(rows: List[Line], cols: Columns) -> str:
    """The row's DESCRIPTION / SIZE text. "Label : value" lines are kept apart (separated by "; "); other lines
    are a sentence wrapped over several lines and are joined with spaces."""
    parts: List[str] = []
    for ln in rows:
        t = ln.text(cols.desc_x, cols.hsn_x)
        if not t:
            continue
        if parts and (t[:1].islower() or (":" not in t and ":" not in parts[-1])):
            parts[-1] = f"{parts[-1]} {t}"
        else:
            parts.append(t)
    return "; ".join(parts)


def read_page(page: pymupdf.Page, pno: int, state: State) -> List[PriceRow]:
    ss = spans(page)
    cols = columns(ss)
    if cols is None:
        return []
    body = [s for s in ss if cols.top <= s.y0 < FOOTER_Y and s.colour != 0xFFFFFF]
    lns = lines(body)
    # Where each heading block starts (for the picture beside it): (y, kind)
    marks: List[float] = [cols.top]
    rows: List[PriceRow] = []
    pending_feature_lines: List[str] = []
    feature_target = None  # "heading" or "group"
    row_lines: List[Tuple[int, Line]] = []

    def flush_features():
        nonlocal pending_feature_lines
        if pending_feature_lines and feature_target == "heading":
            state.heading_features.extend(_join_features(pending_feature_lines))
        elif pending_feature_lines and feature_target == "group":
            state.group_features.extend(_join_features(pending_feature_lines))
        pending_feature_lines = []

    starts: List[Tuple[int, str]] = []  # (line index, kind) of lines that start a new block
    for i, ln in enumerate(lns):
        left = [s for s in ln.spans if s.x0 < cols.desc_x]
        right = [s for s in ln.spans if s.x0 >= cols.hsn_x]
        hsn = [s for s in right if HSN.match(s.text.strip()) and column_of(s, cols) == "hsn"]
        chapter = [s for s in left if s.bold and s.colour == CHAPTER_COLOUR and s.size >= 9.5]
        section = [s for s in left if s.bold and s.size >= 8.6 and s.x0 < 110 and not s.text.strip().isdigit()]
        heading = [s for s in left if s.bold and s.size >= 7.9 and s.x0 >= 110 and not hsn]
        group = [s for s in left if s.bold and s.size < 7.9 and s.x0 >= 110 and not hsn]
        if chapter or section:
            flush_features()
            if chapter:
                state.chapter = clean(" ".join(s.text for s in chapter))
                state.section = None
            if section:
                state.section = clean(" ".join(s.text for s in section))
            state.heading, state.group, state.heading_new = None, None, False
            state.heading_features, state.group_features = [], []
            state.ungrouped_rows = False
            feature_target = None
            starts.append((i, "section"))
            continue
        if heading:
            flush_features()
            text = clean(" ".join(s.text for s in heading))
            if text != SPARES:
                state.last_product_heading = text
            state.heading, state.group, state.heading_page = text, None, pno
            state.heading_new = any(s.text.strip().upper() == "NEW!" for s in ln.spans)
            state.heading_features, state.group_features = [], []
            state.ungrouped_rows = False
            feature_target = "heading"
            starts.append((i, "heading"))
            continue
        if group:
            flush_features()
            if not starts and state.ungrouped_rows:
                # A group printed first on the page, after a heading whose block on the previous page listed its
                # rows directly (no group), starts a block of its own: the heading's box closed on that page. It
                # takes no heading or features from there ("WITH WHEELS" on p26 after ROTARY BARREL PUMP on p25).
                state.heading, state.heading_new, state.heading_features = None, False, []
                state.last_product_heading = None
                state.ungrouped_rows = False
            state.group, state.group_page = clean(" ".join(s.text for s in group)), pno
            state.group_features = []
            feature_target = "group"
            starts.append((i, "group"))
            continue
        if hsn:
            flush_features()
            feature_target = None
            row_lines.append((i, ln))
            starts.append((i, "row"))
            rows.append(_row(ln, cols, pno, state))
            if state.group is None and state.heading not in (None, SPARES):
                state.ungrouped_rows = True
            continue
        if feature_target and not rows_since(starts):
            t = ln.text(-1, cols.hsn_x)
            if t and t.upper() != "NEW!":
                pending_feature_lines.append(t)
    flush_features()

    # Each row's own description: its line and the lines below it, up to the next row or heading.
    for k, (i, ln) in enumerate(row_lines):
        nxt = next((j for j, _ in starts if j > i), len(lns))
        below = lns[i:nxt]
        rows[k].description = _description(below, cols)
        words = " ".join(l.text() for l in below)
        rows[k].row_text = clean(words)
        y1 = lns[nxt].y0 - 1 if nxt < len(lns) else FOOTER_Y
        rows[k].rect = (120.0, round(ln.y0 - 1, 2), round(page.rect.width - 40, 2), round(max(ln.y1 + 1, y1), 2))
        # The block the row belongs to: from the last heading or group start above it to the next one.
        blk = [j for j, kind in starts if j <= i and kind != "row"]
        top = lns[blk[-1]].y0 if blk else cols.top
        rows[k].continued = not blk
        end = next((lns[j].y0 for j, kind in starts if j > i and kind != "row"), FOOTER_Y)
        rows[k].band = (round(top, 2), round(end, 2))
        hb = [j for j, kind in starts if j <= i and kind in ("heading", "section")]
        h_top = lns[hb[-1]].y0 if hb else cols.top
        h_end = next((lns[j].y0 for j, kind in starts if j > i and kind in ("heading", "section")), FOOTER_Y)
        rows[k].heading_band = (round(h_top, 2), round(h_end, 2))
    _assign_pictures(page, rows, pno)
    return rows


def rows_since(starts: List[Tuple[int, str]]) -> bool:
    """True when a row has been printed since the last heading (then plain lines are row text, not features)."""
    for _, kind in reversed(starts):
        if kind == "row":
            return True
        if kind in ("heading", "group", "section"):
            return False
    return False


def _row(ln: Line, cols: Columns, pno: int, state: State) -> PriceRow:
    left = [s for s in ln.spans if s.x0 < cols.desc_x]
    right = sorted((s for s in ln.spans if s.x0 >= cols.hsn_x), key=lambda s: s.x0)
    by = lambda col: [s for s in right if column_of(s, cols) == col]
    hsn = next((s.text.strip() for s in by("hsn") if HSN.match(s.text.strip())), None)
    gst = next((s.text.strip() for s in by("gst") if GST.match(s.text.strip())), None)
    money = re.sub(r"\s+", "", "".join(s.text for s in by("mrp")))
    moq_t = "".join(s.text for s in by("moq")).strip()
    code = clean(" ".join(s.text for s in sorted(left, key=lambda s: s.x0)))
    spare = state.heading == SPARES
    return PriceRow(
        cat_nr=code,
        mrp=float(money.replace(",", "")) if MONEY.match(money) else None,
        mrp_printed=money,
        moq=int(moq_t) if moq_t.isdigit() else None,
        hsn=hsn, gst=gst, page=pno,
        chapter=state.chapter, section=state.section,
        heading=state.heading, group=state.group,
        spares_of=state.last_product_heading if spare else None,
        features=list(state.heading_features) + list(state.group_features),
        description="", row_text="", rect=(0, 0, 0, 0), band=(0, 0),
        new=state.heading_new,
        heading_page=state.heading_page if state.heading else 0,
        group_page=state.group_page if state.group else 0,
    )


def _pictures(page: pymupdf.Page) -> List[Tuple[int, pymupdf.Rect]]:
    """The pictures of the picture column: starting left of the CAT NR. column (a long thin tool, such as a
    magnetic tool holder bar, may reach into the description column). A picture drawn inside a bigger one (an
    inset) is part of it. Inline images (xref 0, such as the grey panel behind the fuel meter on page 35) are not
    pictures that can be saved: the picture drawn on them is taken instead."""
    found = []
    for info in page.get_image_info(xrefs=True):
        r = pymupdf.Rect(info["bbox"])
        if not info["xref"] or r.x0 >= 130 or r.x1 > 300 or max(r.width, r.height) < 30 or r.get_area() < 400 or r.y0 > FOOTER_Y:
            continue
        found.append((info["xref"], r))
    found.sort(key=lambda t: -t[1].get_area())
    out: List[Tuple[int, pymupdf.Rect]] = []
    for xref, r in found:
        if any((r & o).get_area() > 0.6 * r.get_area() for _, o in out):
            continue
        out.append((xref, r))
    return sorted(out, key=lambda t: t[1].y0)


def _assign_pictures(page: pymupdf.Page, rows: List[PriceRow], pno: int) -> None:
    """A row gets the picture printed beside its heading or group block. If the block has one picture, that is
    it; if it has several, the one beside the row itself (or nearest to it). A group without a picture of its
    own takes the one picture of its heading's whole block (two truck drains printed beside one picture),
    unless it is a group of replacement parts. Spares get none, and a picture is never taken from another
    heading's block."""
    pics = _pictures(page)

    def beside(band):
        top, end = band
        return [(xref, r) for xref, r in pics if min(r.y1, end) - max(r.y0, top) >= 0.4 * r.height]

    for row in rows:
        if row.heading == SPARES:
            continue
        inside = beside(row.band)
        block = row.group or row.heading or row.section or "the table"
        # (Not for a block that runs on from the previous page: it keeps its own picture from there, see
        # read_price_list; the heading's picture on this page belongs to another group, e.g. the drum kits on p38.)
        if not inside and row.group and not row.continued and not re.search(r"REPLACEMENT|SPARE", row.group, re.I):
            whole = beside(row.heading_band)
            if len(whole) == 1:
                xref, r = whole[0]
                row.picture = {"xref": xref, "rect": (round(r.x0, 2), round(r.y0, 2), round(r.x1, 2), round(r.y1, 2)),
                               "evidence": (f"the only picture printed beside the price-list heading \"{row.heading}\" "
                                            f"on page {pno}, whose groups include \"{row.group}\""), "page": pno}
            continue
        if not inside:
            continue
        if len(inside) == 1:
            xref, r = inside[0]
            evidence = (f"the only picture printed beside the price-list block \"{block}\" on page {pno}, "
                        f"which lists this product")
        else:
            y = (row.rect[1] + row.rect[3]) / 2
            xref, r = min(inside, key=lambda t: 0 if t[1].y0 <= y <= t[1].y1 else min(abs(t[1].y0 - y), abs(t[1].y1 - y)))
            evidence = (f"the picture printed beside this product's row in the price-list block \"{block}\" "
                        f"on page {pno} (the block has {len(inside)} pictures)")
        row.picture = {"xref": xref, "rect": (round(r.x0, 2), round(r.y0, 2), round(r.x1, 2), round(r.y1, 2)),
                       "evidence": evidence, "page": pno}


def read_price_list(doc: pymupdf.Document, pages: Optional[Sequence[int]] = None) -> List[PriceRow]:
    """Every product line of the price list, in printed order."""
    state = State()
    out: List[PriceRow] = []
    for pno in (pages or range(1, len(doc) + 1)):
        rows = read_page(doc[pno - 1], pno, state)
        # A block that runs on from the previous page, with no picture of its own on this page, keeps the
        # picture printed beside it on the previous page (same heading, same group, no new heading between).
        prev = out[-1] if out else None
        for r in rows:
            if (r.continued and r.picture is None and r.heading != SPARES and prev is not None and prev.picture
                    and prev.page == pno - 1 and (prev.heading, prev.group, prev.section) == (r.heading, r.group, r.section)):
                src = prev.picture
                r.picture = {**src, "evidence": (f"the picture printed beside the price-list block "
                                                 f"\"{r.group or r.heading}\" on page {src['page']}; the block runs on to page {pno}")}
            if not r.continued:
                break
        out += rows
    return out


def code_key(code: Optional[str]) -> str:
    """How a CAT NR. is compared with the catalogues: the same characters, ignoring spaces and letter case."""
    return re.sub(r"\s+", "", code or "").upper()


def price_index(rows: Sequence[PriceRow]) -> Tuple[Dict[str, PriceRow], Dict[str, List[PriceRow]]]:
    """{code: row} for every CAT NR. printed with one MRP, and {code: rows} for any code printed twice with
    different prices or minimum orders (those get no price at all)."""
    seen: Dict[str, List[PriceRow]] = {}
    for r in rows:
        if r.mrp is not None:
            seen.setdefault(code_key(r.cat_nr), []).append(r)
    ok, conflicts = {}, {}
    for k, rs in seen.items():
        if len({(r.mrp, r.moq) for r in rs}) == 1:
            ok[k] = rs[0]
        else:
            conflicts[k] = rs
    return ok, conflicts


def title_of(row: PriceRow) -> Tuple[Optional[str], Optional[str]]:
    """(title, range heading) for a row, all as printed.

    - Spares: the row's own description (e.g. "20V 2000 mAh Lithium Ion battery"); the range is the heading
      the spares are printed under.
    - A group heading naming the product (e.g. "HEAVY DUTY RECHARGEABLE COB WORKLIGHT", "1/2" HEX IMPACT
      SOCKETS", "BENCH VICES - FIXED BASE"): the group heading. (The bigger heading above it is not given as
      its range: on some pages it names only the first products under it, e.g. BEARING PULLERS above the
      bottle jacks and bench vices.)
    - Otherwise the product heading (e.g. "IMPACT WRENCHES"); a "LABEL : VALUE" group heading such as
      "MAX TORQUE : 400 NM" is the product's variant, not its name.
    """
    if row.heading == SPARES:
        return (row.description or None), row.spares_of
    if row.group and ":" not in row.group:
        return row.group, None
    return row.heading or row.group, None


def title_page(row: PriceRow) -> int:
    """The page the product's title (title_of) is printed on: the row's own page, or for a block that runs on to
    the next page the page its heading or group heading is printed on."""
    if row.heading == SPARES:
        return row.page  # a spare's title is its own row's description
    if row.group and ":" not in row.group:
        return row.group_page or row.page
    if row.heading:
        return row.heading_page or row.page
    return row.group_page or row.page


def records(doc: pymupdf.Document, pdf: str, extractor, pages: Optional[Sequence[int]] = None) -> List[ProductRecord]:
    """One product record per price-list row (the website shows only those no catalogue prints)."""
    rows = read_price_list(doc, pages)
    out: List[ProductRecord] = []
    saved: Dict[Tuple[int, Tuple[float, ...]], Any] = {}
    for row in rows:
        page = doc[row.page - 1]
        title, range_heading = title_of(row)
        specs: Dict[str, Any] = {}
        if row.description:
            specs["table_description"] = row.description
        if row.group and ":" in row.group:
            specs["variant_label"] = row.group
        if range_heading:
            specs["price_list_heading"] = range_heading
        if row.section or row.chapter:
            specs["catalogue_section"] = row.section or row.chapter
        printed_on = title_page(row)
        if printed_on != row.page:  # the title is the heading of a block that began on an earlier page (p37 -> p38)
            specs["title_page"] = printed_on
        images = []
        if row.picture:
            pic_page = row.picture["page"]
            key = (pic_page, row.picture["rect"])
            if key not in saved:
                # _pictures() already chose this picture (longest side >= 30 pt, area >= 400 pt2); the low min_side
                # keeps thin pictures such as the magnetic tool holder bars on page 9 (94 x 12 pt).
                cands = extractor.extract_page_product_images(doc[pic_page - 1], pdf, pic_page, min_side=5, min_area=225,
                                                              only=[row.picture["rect"]])
                saved[key] = cands[0] if cands else None
            if saved[key] is not None:
                images.append(extractor.make_ref(saved[key], "product_family", row.picture["evidence"], 0.85))
        complete = row.mrp is not None and row.hsn and row.moq is not None and title
        out.append(ProductRecord(
            product_name=row.cat_nr or "unknown",
            cat_nr=row.cat_nr or None,
            ord_nr=None,
            sub_title=title,
            description=" ".join(row.features) or None,
            features=row.features,
            specifications=specs,
            source_pdf=pdf,
            physical_page_number=row.page,
            catalog_page_label=str(row.page),
            bounding_box=BoundingBox(x0=row.rect[0], y0=row.rect[1], x1=row.rect[2], y1=row.rect[3],
                                     page_width=round(page.rect.width, 2), page_height=round(page.rect.height, 2)),
            extraction_method="native_pdf",
            confidence=0.9 if complete else 0.6,
            verification_status="unverified" if complete else "needs_review",
            images=images,
            editorial_notes=[EditorialReviewNote(
                field_name="ord_nr", published_value="[Not printed]",
                suspected_issue="The price list prints no ORD NR. (order number) column: the product is identified by its CAT NR.",
                suggested_correction=None,
                source_page_reference=f"{pdf} Physical Page {row.page}, price list row {row.cat_nr}",
                review_status="pending_review")],
            raw_text_snippet=" / ".join(x for x in (row.chapter, row.section, row.heading, row.group) if x) or None,
            source_row_text=row.row_text,
        ))
    return out


def row_dict(row: PriceRow) -> Dict[str, Any]:
    """A row as plain data (for reports and the website's price data)."""
    return {k: getattr(row, k) for k in ("cat_nr", "mrp", "mrp_printed", "moq", "hsn", "gst", "page", "chapter", "section",
                                          "heading", "group", "spares_of", "description", "new")}
