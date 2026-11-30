"""Pictures for CC-07 / FUEL CAT 400 products the rules 3.0.0 grid rule leaves without one (rules 3.4.0).

Asked for by the owner on 30 Nov 2026 ("yes do the pictures"): 851 of the 1,941 Fluid Handling CC-07 products
had no confirmed picture. These rules run only for a product the grid rule (grid_tables.grid_picture) gave no
picture or an unconfirmed one; a confirmed picture is never changed. Every picture is checked on the printed
page; anything unclear stays without a picture.

Where a picture is: where it actually draws ("ink_rect": a picture's box may hold wide transparent margins,
p91). Which words it prints (PageView._assign): each word outside the tables (and their "ORDERING INFORMATION"
line), the page header and the section tabs (white text) goes to the nearest picture beside it (within 180 pt),
under it (45 pt) or above it (70 pt, counted 12 pt further: codes and captions are printed under their
pictures); a name heading a block in one half of the page belongs to the picture after it in that half (p64,
p91). Pictures down to 900 pt2 take part, so a code printed by a small photo labels that photo; words printed
by a small inset on a larger picture belong to both. In this order, each with its reason:

a. Own code: a picture with the product's own code printed within 50 pt of it, on its page or on the page before
   (a page turn: the battery adaptors pictured on p55, their rows on p56), small photos included; or the only
   photo printed right above a product's own one- or two-line table (the blow gun accessories, p338), unless it
   is a fluid icon or labelled for another product. A kit never takes a small photo of one of its parts.
b. Type: the picture captioned "TYPE: X" for a product whose table prints X in its TYPE column (the blow gun
   tubes, p345, p349; also on the page before). On a page that pictures types one by one, a product whose own
   type picture is unclear (captioned with another type too) or not found gets none.
d. Variant label: a picture labelled with a family tag that names the product's code, also when the label is
   printed beside the picture (the couplers BHC-10, HOC-1, PCN-1, p64), when it leaves out parts of the code
   ("G5-CL" names G5RF/B-CL) and for small photos (G-16/ZN, p45); the most specific tag wins, then the label
   printed closest to its picture; never a picture printed beyond another table, never an ordinary word in
   capitals ("KIT").
c. Caption: the picture whose caption, header or side label prints every word of the product's table section
   ("BENT", "GRAVITY DRAIN", "OIL / MEDIUM PRESSURE HOSE REELS") or description (a description printed over two
   rows is read whole), with at most 4 other words; with several, the one with the fewest other words. A caption
   is a whole printed line in capitals, a block's first line or a line of a short label block, never a line of
   running text.
   Order: code-shaped labels (d), then a near-exact caption (one other word at most: "360° Z Swivel", p115),
   then plain names in capitals (APG, HFC, FS: d), then any caption (c).
   A picture carrying a label that names another product (a variant, a kit constituent: "ALA/01") or captioned
   for a product of another table or section is never used by the rules below for this product.
   Spare and replacement parts (hoses, barrels, chargers, service parts) stop here: they never take the
   picture of the product they fit.
e. Block: the only (or clearly largest) picture printed beside or above the product's table, in its own
   column (with two blocks side by side, its half of the page) and below the table above it (grid pages:
   fitting sets p82-85, adaptor blocks p91, p93); for a kit pictured as its parts, the largest. Of two boxes of
   nearly the same picture, the tighter one.
f. Section: the section picture (image_sections rule 2) among those pictures, then the clearly largest
   picture of the section above the table (rule 7: a kit's photo, not its constituents); never one from another
   column while the table's own block has a picture (p71).
g. One table: on a page with one ordering table, its only (or clearly largest) picture.
   In e-g a small unlabelled photo (the tool in use) gives way to a picture at least twice as large labelled
   for another product of the same table (G6P / G7P, p48).
h. Page turn: a page without a title whose table continues the page before (that page prints no table):
   that page's clearly largest picture, for a product whose code begins with that page's tab ("BGG").
i. Another size: the picture labelled with the same model in another size (oil cans: MP22/R takes MP23/R).
l. A family continued: on a page without pictures under a "(continued)" title, the picture on the family's
   first page captioned with the product's table section or the shape its description begins with (grease
   fittings "Straight", "45°", p78 for p80-81).
j. Last resort (image_sections rule 10 a, b, e; d, a family continued, only on a page without pictures).
k. A related product: the picture labelled (also beside it) for another product of the same table section, or
   whose code shares this code's whole first part, the one sharing most of the code, then most description
   words; never one whose description shares no word with this one's (feeders GFD/PA take the GFD/PP picture,
   p76; a 220 V AC pump never the 12 V DC one, p241).
"""

import re
from typing import Any, Callable, Dict, List, Optional, Sequence, Tuple

import pymupdf

from .grid_tables import tag_match
from .image_sections import (_choose, last_resort_picture, main_section_picture,
                             section_picture)
from .printed_titles import PageTitles

Cand = Dict[str, Any]
Box = Sequence[float]
Pick = Tuple[Cand, str, str, str]  # picture, association type, evidence, rule letter

SIZE_MIN = 5000     # pt2: the image reader's own floor for a product picture
PAGE_SHARE = 0.75   # a picture covering more of the page than this is a chapter photo, not a product's
SMALL_SIDE = 15     # the small-picture pass (rule a): pictures down to 15 pt a side ...
SMALL_AREA = 900    # ... and 900 pt2 (a kit never takes a picture this small: is_kit)
HEADER = 95         # page header band (title, tabs): its words label no picture
SPARE = re.compile(r"\b(spares?|replacement|repair kit|service parts?|barrel only)\b", re.I)
STOP = {"with", "and", "the", "for", "of", "in", "on", "a", "an", "to", "only", "series", "available", "x", "or"}
TOKEN = re.compile(r"[A-Z][A-Z0-9]*(?:[/\-.][A-Z0-9]+)*")
FLUID_WORDS = {"diesel", "kerosene", "gasoline", "petrol", "water", "oil", "oils", "light", "urea", "def", "antifreeze",
               "windshield", "fluid", "detergents", "soap", "bio", "biodiesel", "adblue", "alcohol", "fluids", "upto",
               "blends", "20", "100"}


def _clean(t: str) -> str:
    return t.strip(" ,;:()[]*'\"’“”").rstrip(".")


def _parts(code: str) -> List[str]:
    """A code's parts split at / and - and where letters follow digits (G4PST -> G4, PST)."""
    out: List[str] = []
    for p in re.split(r"[-/]", code):
        out += [x for x in re.findall(r"[A-Z]*\d+(?:\.\d+)?|[A-Z]+", p) if x]
    return out


def names(tag: str, code: str) -> int:
    """How specifically a printed label names a code (0 = not at all): the grid rule's tag match, or, when
    the label leaves out some of the code's parts, its parts in order each beginning one of the code's
    parts, the first one the code's first ("G5-CL" names G5RF/B-CL; "G4PST-CL" names G4RF/PST/B-CL)."""
    if not tag or not code:
        return 0
    if tag == code:
        return 100
    s = tag_match(tag, code)
    if s:
        return s
    t, c = _parts(tag), _parts(code)
    if t and len(t) >= 2 and c[:len(t)] == t:
        return sum(len(x) for x in t)  # the code begins with every part of the label (G-16/ZN for G-16/ZN/B)
    if not t or not c or len(t[0]) < 2 or not c[0].startswith(t[0]):
        return 0
    i = 1
    for tp in t[1:]:
        # (a one-letter part must be a whole part of the code: "ABG/3B" never names ABG/3/1-4F/BSP, p339)
        while i < len(c) and not (c[i] == tp if len(tp) == 1 else c[i].startswith(tp)):
            i += 1
        if i == len(c):
            return 0
        i += 1
    return sum(len(x) for x in t) - 1  # just below an equally long strict match


def _strong(t: str) -> bool:
    """A token shaped like a catalogue code of some product: a separator, a digit and two letters (ALA/01)."""
    return bool(re.search(r"[/\-]", t) and re.search(r"\d", t) and len(re.findall(r"[A-Z]", t)) >= 2)


def size_of(k: str) -> Optional[Tuple[str, int]]:
    """The code with its size number taken out: the first part with a number (MP22/R -> MP#/R, 22; OC/15/BS/R ->
    OC/#/BS/R, 15; MP22B/R -> MP##B/R, 22: with letters after it, the number keeps its digit count). A single digit
    followed by letters (G1R, against G10R) is a model, not a size: None."""
    segs = re.split(r"(/)", k)
    for i, s in enumerate(segs):
        m = re.fullmatch(r"([A-Z]*)(\d+)([A-Z]*)", s)
        if m:
            suffix = m.group(3)
            mark = "#" if not suffix else "#" * len(m.group(2)) + suffix  # letters after: same digit count only
            if suffix and len(m.group(2)) < 2:
                return None
            return "".join(segs[:i] + [m.group(1) + mark] + segs[i + 1:]), int(m.group(2))
        if re.search(r"\d", s):
            return None
    return None


def is_kit(row: Dict[str, Any]) -> bool:
    """A kit or set of several items: its picture is never a single small photo of one of its parts (p340)."""
    code = row.get("cat_nr") or ""
    text = " ".join(str(x or "") for x in (row.get("table_section"), row.get("description")))
    return code.startswith("KIT") or "/KIT" in code or bool(re.search(r"\bkits?\b", text, re.I))


def is_spare(row: Dict[str, Any]) -> bool:
    text = " ".join(str(x or "") for x in (row.get("table_section"), row.get("description"), row.get("source_row_text")))
    return bool(SPARE.search(text))


def _stem(w: str) -> str:
    return w[:-1] if len(w) > 2 and w.endswith("s") and not w.endswith("ss") else w


def _words_of(text: str) -> List[str]:
    """Lower-case words without little words, plurals as singular ("SWIVELS" = "Swivel", "gms" = "gm")."""
    return [_stem(w) for w in re.findall(r"[a-z0-9°]+", (text or "").lower().replace("°", "")) if w not in STOP]


class PageView:
    """One page's pictures (repeated placements of one picture counted once), the words printed by each, and
    the page tabs. Pictures too small to be candidates (down to SMALL_SIDE / SMALL_AREA) are kept as places
    only; `real` draws one of them as a picture file when a rule picks it (`materialize`)."""

    def __init__(self, page: pymupdf.Page, cands: Sequence[Cand], table_cells: Sequence[pymupdf.Rect],
                 rows: Sequence[Dict[str, Any]], materialize: Optional[Callable[[Box], List[Cand]]] = None):
        self.page = page
        self.rows = list(rows)
        self.area = page.rect.width * page.rect.height
        self.materialize = materialize
        self.cands = self._dedupe(list(cands))
        known = {self._key(c) for c in self.cands}
        self.small: List[Cand] = []
        for img in page.get_images():
            for r in page.get_image_rects(img[0]):
                k = tuple(int(round(v)) for v in r)
                if (r.width * r.height >= SMALL_AREA and min(r.width, r.height) >= SMALL_SIDE and k not in known
                        and r.y1 >= 60 and r.y0 <= 810 and r.x0 >= -10 and r.x1 <= page.rect.width + 10):
                    self.small.append({"rect": (r.x0, r.y0, r.x1, r.y1), "area": r.width * r.height, "label_text": "", "small": True})
                    known.add(k)
        self._index = {self._key(c): i for i, c in enumerate(self.all())}
        self.tables = sorted({tuple(r["table_bbox"]) for r in rows if r.get("table_bbox")})
        self.codes = sorted({c for r in rows for c in (r.get("cat_nr"), r.get("model_code")) if c})
        self.lines: Dict[int, List[List[Any]]] = {}   # picture index -> its printed lines (words)
        self._assign(table_cells)
        self.tabs = self._tabs()
        self._memo: Dict[Any, Any] = {}

    @staticmethod
    def _key(c: Cand) -> Tuple[int, int, int, int]:
        return tuple(int(round(v)) for v in c["rect"])  # type: ignore[return-value]

    def _dedupe(self, cs: List[Cand]) -> List[Cand]:
        out: Dict[Tuple[int, int, int, int], Cand] = {}
        for c in cs:
            k = self._key(c)
            if k not in out:
                out[k] = dict(c)
            elif c.get("label_text"):
                out[k]["label_text"] = (out[k].get("label_text", "") + " " + c["label_text"]).strip()
        return list(out.values())

    def all(self) -> List[Cand]:
        return self.cands + self.small

    def real(self, c: Cand) -> Optional[Cand]:
        """The picture as a candidate with its picture file (a small one is drawn now)."""
        if not c.get("small"):
            return c
        made = self.materialize(c["rect"]) if self.materialize else []
        return max(made, key=lambda m: m["area"]) if made else None

    def _assign(self, table_cells: Sequence[pymupdf.Rect]) -> None:
        """Each word outside the tables (with their "ORDERING INFORMATION" line) and the header band goes to the
        nearest picture it is printed by, small pictures included:
          - beside it: at its height (or up to 30 pt above its top, +12 pt), within 180 pt; a name heading a block
            in one half of the page belongs to the picture after it in that half, not to the picture before it in
            the other half (p64, p91);
          - above or under it: over its width (25 pt either side), within 45 pt under it or 70 pt above it; a word
            above a picture counts 12 pt further, as codes and captions are printed under their pictures ("TYPE:
            X1", p345);
          - on it: 0.
        Words printed by a small inset placed on a larger picture (a close-up of a hose end) belong to both."""
        anchors: List[Tuple[Box, Optional[int]]] = [(_geo(c), i) for i, c in enumerate(self.all())]
        anchors_by = {i: g for g, i in anchors}
        boxes = [pymupdf.Rect(t[0] - 2, t[1] - 14, t[2] + 2, t[3] + 2) for t in self.tables]
        # white text sits on a section's orange tab ("TRL-60", p306): it names the section, it labels no picture
        white = [pymupdf.Rect(s["bbox"]) for b in self.page.get_text("dict")["blocks"] for line in b.get("lines", [])
                 for s in line["spans"] if s["color"] == 0xFFFFFF and s["text"].strip()]
        owned: Dict[int, List[Any]] = {}
        self.dist: Dict[Tuple[int, str], float] = {}
        for w in self.page.get_text("words"):
            r = pymupdf.Rect(w[:4])
            if w[1] < HEADER or any(r.intersects(c) for c in table_cells) or any(r.intersects(b) for b in boxes):
                continue
            if any(pymupdf.Rect(wb).contains(pymupdf.Point((w[0] + w[2]) / 2, (w[1] + w[3]) / 2)) for wb in white):
                continue
            cy = (w[1] + w[3]) / 2
            near = []
            for rect, idx in anchors:
                x0, y0, x1, y1 = rect
                dx = max(0.0, x0 - w[2], w[0] - x1)
                dy = max(0.0, y0 - w[3], w[1] - y1)
                area = (x1 - x0) * (y1 - y0)
                side = "right" if w[0] >= x1 - 2 else "left" if w[2] <= x0 + 2 else "on"
                # (ranking distance, area, picture, side, real distance): the 12 pt for a word above a picture
                # only decides between pictures; the real distance is what rules a and d measure
                if y0 - 2 <= cy <= y1 + 2:
                    if dx <= 180:
                        near.append((dx, area, idx, side, dx))
                elif w[2] >= x0 - 25 and w[0] <= x1 + 25 and (dy <= 45 or (cy < y0 and dy <= 70)):
                    near.append((dy + (12 if cy < y0 else 0) + (dx if dx > 0 else 0), area, idx, "col", dy + dx))
                elif y0 - 30 <= cy < y0 and 0 < dx <= 180:
                    near.append((dx + 12, area, idx, side, dx))
            # a name heading a block in one half of the page belongs to the picture after it in that half, not to
            # the picture before it in the other half (p64, p91); otherwise the nearest (oil cans, p182)
            mid = self.page.rect.width / 2
            half = lambda x: x < mid
            cxw = (w[0] + w[2]) / 2
            rights = [n for n in near if n[3] == "left" and half((anchors_by[n[2]][0] + anchors_by[n[2]][2]) / 2) == half(cxw)]
            lefts = [n for n in near if n[3] == "right" and half((anchors_by[n[2]][0] + anchors_by[n[2]][2]) / 2) != half(cxw)]
            if rights and lefts:
                near = [n for n in near if n not in lefts]
            if near:
                _, _, idx, _, d = min(near, key=lambda n: (n[0], n[1]))
                if idx is not None:
                    owned.setdefault(idx, []).append(w)
                    k = (idx, _clean(w[4]))
                    self.dist[k] = min(d, self.dist.get(k, 1e9))
        pics = self.all()
        for i, c in enumerate(pics):
            if c.get("small") and i in owned:
                sx0, sy0, sx1, sy1 = c["rect"]
                host = next((j for j, b in enumerate(self.cands) if b["rect"][0] - 2 <= sx0 and sx1 <= b["rect"][2] + 2
                             and b["rect"][1] - 2 <= sy0 and sy1 <= b["rect"][3] + 2), None)
                if host is not None:
                    owned.setdefault(host, []).extend(owned[i])
                    for (j, t), d in list(self.dist.items()):
                        if j == i:
                            self.dist[(host, t)] = min(d, self.dist.get((host, t), 1e9))
        for i, ws in owned.items():
            # a line of words printed together; words at the same height but further apart (a label beside a
            # paragraph line, "Straight" next to "finish") are separate lines
            heights: List[List[Any]] = []
            for w in sorted(ws, key=lambda w: (w[1], w[0])):
                if heights and abs(heights[-1][0][1] - w[1]) < 3.5:
                    heights[-1].append(w)
                else:
                    heights.append([w])
            lines: List[List[Any]] = []
            for h in heights:
                h.sort(key=lambda w: w[0])
                lines.append([h[0]])
                for w in h[1:]:
                    if w[0] - lines[-1][-1][2] <= 12:
                        lines[-1].append(w)
                    else:
                        lines.append([w])
            self.lines[i] = lines

    def _tabs(self) -> List[str]:
        out = []
        for b in self.page.get_text("dict")["blocks"]:
            for line in b.get("lines", []):
                for s in line["spans"]:
                    if s["color"] == 0xFFFFFF and s["bbox"][1] < 110 and s["text"].strip():
                        out += [t for t in (_clean(x) for x in s["text"].split()) if TOKEN.fullmatch(t)]
        return out

    def index(self, c: Cand) -> int:
        return self._index[self._key(c)]

    def text_words(self, c: Cand) -> List[str]:
        """Every word printed by the picture, as assigned here (by where the picture actually draws; the image
        reader's own guess by box is not used)."""
        k = ("words", self._key(c))
        if k not in self._memo:
            ws: List[str] = []
            for line in self.lines.get(self.index(c), []):
                ws += [w[4] for w in line]
            self._memo[k] = ws
        return self._memo[k]

    def tags(self, c: Cand) -> List[str]:
        """Label words shaped like a code or a family tag (capitals, digits, / -)."""
        k = ("tags", self._key(c))
        if k not in self._memo:
            self._memo[k] = [t for t in (_clean(x) for x in self.text_words(c)) if len(t) >= 2 and TOKEN.fullmatch(t)]
        return self._memo[k]

    def caption_sets(self, c: Cand) -> List[set]:
        """Short printed lines by the picture (10 words or fewer), up to three together, as word sets. A caption
        is a label: a line in capitals ("TRUCK DRAIN WITH MANUAL ROTARY PUMP"), the first line of a text block, or a
        line of a short label block (three lines at most, four words a line at most); never a line from a
        paragraph ("discharge spouts - rigid or", p188)."""
        k = ("caps", self._key(c))
        if k not in self._memo:
            if not hasattr(self, "_block_lines"):
                self._block_lines: Dict[int, int] = {}
                per_line: Dict[Tuple[int, int], int] = {}
                for w in self.page.get_text("words"):
                    self._block_lines[w[5]] = max(self._block_lines.get(w[5], 0), w[6] + 1)
                    per_line[(w[5], w[6])] = per_line.get((w[5], w[6]), 0) + 1
                self._per_line = per_line
                self._block_wide = {b: max(n for (bb, _), n in per_line.items() if bb == b) for b in self._block_lines}
            label = lambda w: w[6] == 0 or (self._block_lines.get(w[5], 1) <= 3 and self._block_wide.get(w[5], 1) <= 4)
            caps = lambda l: all(not any(ch.islower() for ch in w[4]) for w in l)  # a header in capitals
            # a whole printed line, not the end of one whose start went to another picture
            whole = lambda l: len(l) >= self._per_line.get((l[0][5], l[0][6]), 0)
            lines = [[w[4] for w in l] for l in self.lines.get(self.index(c), [])
                     if len(l) <= 10 and (caps(l) or (whole(l) and all(label(w) for w in l)))]
            wins = []
            for i in range(len(lines)):
                for j in range(i + 1, min(i + 3, len(lines)) + 1):
                    wins.append(set(_words_of(" ".join(w for l in lines[i:j] for w in l))))
            self._memo[k] = wins
        return self._memo[k]

    def is_icon(self, c: Cand) -> bool:
        """A fluid icon (the "FLUIDS" panel: DIESEL, KEROSENE, WATER ...): only fluid names printed by it."""
        ws = _words_of(" ".join(self.text_words(c)))
        return bool(ws) and all(w in FLUID_WORDS for w in ws)

    def captioned(self, c: Cand, ph: Sequence[str]) -> Optional[int]:
        """Fewest other words in a caption of the picture holding every word of the phrase; None if none does.
        A caption is a label, not running text: at most 4 other words (2 for a one-word phrase such as BENT)."""
        k = ("cap", self._key(c), tuple(ph))
        if k not in self._memo:
            best = None
            limit = 2 if len(ph) == 1 else 4
            for ws in self.caption_sets(c):
                if set(ph) <= ws and len(ws - set(ph)) <= limit:
                    extra = len(ws - set(ph))
                    best = extra if best is None else min(best, extra)
            self._memo[k] = best
        return self._memo[k]

    def label_distance(self, c: Cand, tag: str) -> float:
        """How far from the picture the label is printed (0 inside it)."""
        return self.dist.get((self.index(c), tag), 1e9)


PLAIN_WORDS = {"KIT", "KITS", "SET", "SETS", "NEW", "TYPE", "PUMP", "PUMPS", "GUN", "GUNS", "HOSE", "AIR", "OIL",
               "PIECE", "PCS", "PC", "STYLE", "SERIES", "WITH", "AND", "FOR", "THE"}


def _real_for(tag: str, codes: Sequence[str]) -> bool:
    """A label naming a product printed in these tables. A plain word in capitals (APG, FS) counts only as a
    whole first part of one of the codes, and never an ordinary word ("8 PIECE INDUSTRIAL KIT", p347)."""
    if re.search(r"[\d/\-]", tag):
        return any(names(tag, k) for k in codes)
    return tag not in PLAIN_WORDS and any(re.split(r"[-/]", k)[0] == tag for k in codes)


def _geo(c: Cand) -> Box:
    """Where a picture actually draws (its box may hold wide transparent margins; rules 3.4.0)."""
    return c.get("ink_rect") or c["rect"]


def _mid(c: Cand) -> Tuple[float, float]:
    x0, y0, x1, y1 = _geo(c)
    return (x0 + x1) / 2, (y0 + y1) / 2


def _pick_text(c: Cand, n: int, what: str) -> str:
    return ("the only picture" if n == 1 else f"the clearly largest of {n} pictures") + " " + what


def cc07_picture(row: Dict[str, Any], view: PageView, prev: Optional[PageView], titles: PageTitles, page_number: int,
                 catalog_label: str, family_cands: Optional[Callable[[int], List[Cand]]] = None,
                 family_view: Optional[Callable[[int], PageView]] = None) -> Optional[Pick]:
    """The picture for a CC-07 / FUEL product without a confirmed one (rules 3.4.0, see the module text)."""
    code = row.get("cat_nr")
    if not code:
        return None
    page = view.page
    tb = row.get("table_bbox")
    codes_here = view.codes + (prev.codes if prev else [])
    views = [(view, page_number)] + ([(prev, page_number - 1)] if prev else [])
    kit = is_kit(row)

    def named(tag: str) -> int:
        """How specifically a label names this product (0: not at all)."""
        if re.search(r"[\d/\-]", tag):
            return names(tag, code)
        return 3 if re.split(r"[-/]", code)[0] == tag else 0

    def labelled_other(v: PageView, c: Cand) -> bool:
        """The picture carries a label naming another product printed here (a variant), or a code-shaped label
        printed right by it (a kit constituent: ALA/01; not a part named in the text beside it, FCNA-60, p227)."""
        codes = v.codes + codes_here
        return any(not named(t) and (_real_for(t, codes) or (_strong(t) and v.label_distance(c, t) <= 50))
                   for t in v.tags(c))

    def between(v: PageView, c: Cand) -> bool:
        """Another table is printed between the picture and this product's table (the next block's)."""
        if not tb:
            return False
        cy = _mid(c)[1]
        x0, _, x1, _ = _geo(c)
        return any(t != tuple(tb) and t[1] >= cy and t[3] <= tb[1] + 2 and min(t[2], x1) - max(t[0], x0) > 5
                   for t in v.tables)

    # a. own code (big or small picture; this page, then the page before)
    for v, n in views:
        # (a kit's label may join its gun and its spare: "G5P/GRS/3.5T/CT/2G" labels GRS/3.5T/CT/2G too)
        # printed close to the picture (50 pt): a code over a photo too thin to read never reaches a neighbour
        hits = [c for c in v.all() if any((t == code or t.endswith("/" + code)) and v.label_distance(c, t) <= 50
                                          for t in v.tags(c)) and not (kit and c["area"] < SIZE_MIN)]
        if hits:
            c = v.real(max(hits, key=lambda c: c["area"]))
            if c is not None:
                where = "" if n == page_number else f" on the page before (PDF page {n})"
                return c, "direct_product", f"product code {code} printed beside the picture{where}", "a"
    if tb:
        n_rows = sum(1 for r in view.rows if r.get("table_bbox") == tb)
        if n_rows <= 2:
            above = [c for c in view.all() if tb[1] - 45 <= _geo(c)[3] <= tb[1] + 3
                     and tb[0] - 5 <= _mid(c)[0] <= tb[2] + 5
                     and not any(t != tuple(tb) and t[1] >= _geo(c)[3] - 2 and t[3] <= tb[1] + 2
                                 and t[0] < _mid(c)[0] < t[2] for t in view.tables)]
            # one photo only, a fair share of the table's width, never a fluid icon (DIESEL, KEROSENE) and never
            # a photo labelled for another product (a kit's constituent printed over the kit's own table, p96)
            c = above[0] if len(above) == 1 and _geo(above[0])[2] - _geo(above[0])[0] >= 0.2 * (tb[2] - tb[0]) \
                and not view.is_icon(above[0]) and not labelled_other(view, above[0]) \
                and not (kit and above[0]["area"] < SIZE_MIN) else None
            c = view.real(c) if c is not None else None
            if c is not None:
                return c, "product_family", "the picture printed directly above this product's own one-line table", "a"

    # a description printed over two rows ("Soft rubber" / "star tip", p343): a row whose description starts in
    # lower case continues the row above, and both rows have the whole description
    full: Dict[int, str] = {}
    for prev_r, r in zip([None] + view.rows[:-1], view.rows):
        d = (r.get("column_specs") or {}).get("DESCRIPTION") or r.get("description") or ""
        full[id(r)] = d
        if prev_r is not None and d[:1].islower() and prev_r.get("table_bbox") == r.get("table_bbox") and full.get(id(prev_r)):
            full[id(prev_r)] = full[id(r)] = full[id(prev_r)] + " " + d

    def phrase(r: Dict[str, Any]) -> List[List[str]]:
        """The words a caption must print for the row: its table section (one word is enough there: BENT,
        STRAIGHT) and its description (two words at least)."""
        out: List[List[str]] = []
        for src, least in ((r.get("table_section"), 1), (full.get(id(r)), 2)):
            ws = _words_of(src or "")
            if len(ws) >= least and not (len(ws) == 1 and ws[0].isdigit()) and ws not in out:
                out.append(ws)
        return out

    def type_of(r: Dict[str, Any]) -> Optional[str]:
        for k, val in (r.get("column_specs") or {}).items():
            if k.strip().upper() == "TYPE" and val and len(val.strip()) <= 3:
                return val.strip().upper()
        return None

    def types_of(v: PageView, c: Cand) -> set:
        ws = [_clean(w).upper() for w in v.text_words(c)]
        return {ws[i + 1] for i in range(len(ws) - 1) if ws[i] == "TYPE"}

    def typed(v: PageView, c: Cand, t: str) -> bool:
        """The picture is captioned "TYPE: t", and with no other type (two type captions by one picture: which
        is its own is not clear, p349)."""
        return types_of(v, c) == {t}

    # b. type
    t = type_of(row)
    if t:
        for v, n in views:
            hits = [c for c in v.all() if typed(v, c, t)]
            c = v.real(hits[0]) if len(hits) == 1 else None
            if c is not None:
                where = "" if n == page_number else f" on the page before (PDF page {n})"
                return c, "product_family", f"the picture captioned “TYPE: {t}”{where}, the type printed in this product's row", "b"
        if any(types_of(v, c) for v, _ in views for c in v.all()):
            # the page pictures its types one by one: this type's picture is unclear (captioned with another type
            # too) or not found; any other picture would be another type's
            return None

    # d. Variant label: labels printed by the picture that name this code, the most specific, then the one printed
    # closest to its picture; small photos count; never a picture printed beyond another table.
    def variant(plain: bool):
        """(pick or None, ambiguous): code-shaped labels (G5-CL, BHC-10) or plain names in capitals (HFC, APG)."""
        scored = []
        for c in view.all():
            for tag in set(view.tags(c)):
                if bool(re.search(r"[\d/\-]", tag)) == plain or not _real_for(tag, codes_here):
                    continue
                s = named(tag)
                far = view.label_distance(c, tag)
                # (an exact code: rule a's 50 pt; a kit: no small photo of one of its parts)
                if s and not between(view, c) and not (s == 100 and far > 50) and not (kit and c["area"] < SIZE_MIN):
                    scored.append((s, -far, tag, c))
        if not scored:
            return None, False
        best = max(x[0] for x in scored)
        top = [x for x in scored if x[0] == best]
        closest = max(x[1] for x in top)
        top = {view._key(x[3]): x for x in top if x[1] == closest}
        if len(top) == 1:
            _, _, tag, c = next(iter(top.values()))
            c = view.real(c)
            if c is not None:
                t, k = _parts(tag), _parts(code)
                if tag == code or tag_match(tag, code) or (len(t) >= 2 and k[:len(t)] == t) or not re.search(r"[\d/\-]", tag):
                    why = f"picture labelled {tag}, the family tag its code {code} begins with"
                else:  # (a label leaving out parts of the code: "G5-CL" for G5RF/B-CL)
                    why = f"picture labelled {tag}, the family label of {code} (the label leaves out parts of the code)"
                return (c, "product_family", why, "d"), False
        return None, True  # several pictures name it equally: unconfirmed

    # c. Caption: the fewest other words; a near-exact caption (one other word at most) outranks a plain name in
    # capitals ("360° Z Swivel" for the Z swivels, not the swivel labelled HFC, p115), a looser one does not
    # (the APG valve labelled APG, not the APG-PR photo whose caption also says "grease control valve", p112).
    def caption():
        for ph in phrase(row):
            scored = [(view.captioned(c, ph), c) for c in view.cands if not between(view, c)]
            scored = [(e, c) for e, c in scored if e is not None]
            if scored:
                best = min(e for e, _ in scored)
                top = [c for e, c in scored if e == best]
                if len(top) == 1:
                    return (top[0], "product_family", f"the picture captioned with the words of this product's "
                                                      f"“{' '.join(ph)}”", "c"), best
        return None, None

    pick, unsure = variant(plain=False)
    if pick or unsure:
        return pick
    by_caption, extra = caption()
    if by_caption and extra <= 1:
        return by_caption
    pick, unsure = variant(plain=True)
    if pick or unsure:
        return pick
    if by_caption:
        return by_caption

    def for_another(v: PageView, c: Cand) -> bool:
        """The picture is labelled for another product (a variant, a kit constituent) or captioned for one: for a
        row of another table, or for a row whose own caption words differ (rows of one table printed alike, with
        no words of their own, are not told apart by a caption, p343)."""
        if labelled_other(v, c):
            return True
        mine = phrase(row)
        for r in v.rows:
            if r is row or r.get("cat_nr") == code:
                continue
            if not mine and r.get("table_bbox") == tb:
                continue
            for ph in phrase(r):
                if ph in mine:
                    continue
                if v.captioned(c, ph) is not None and not any(v.captioned(c, p2) is not None for p2 in mine):
                    return True
        return False

    if is_spare(row):
        return None

    def usable(v: PageView) -> List[Cand]:
        """Pictures of a product's size not labelled for another product. Of two boxes of nearly the same picture
        (a photo and the larger box drawn behind it), the tighter one."""
        cs = [c for c in v.cands if SIZE_MIN <= c["area"] < PAGE_SHARE * v.area and not for_another(v, c)]

        def inter(a: Cand, b: Cand) -> float:
            ax0, ay0, ax1, ay1 = a["rect"]
            bx0, by0, bx1, by1 = b["rect"]
            return max(0.0, min(ax1, bx1) - max(ax0, bx0)) * max(0.0, min(ay1, by1) - max(ay0, by0))
        return [c for c in cs if not any(d is not c and d["area"] < c["area"] and d["area"] >= 0.6 * c["area"]
                                         and inter(c, d) >= 0.7 * d["area"] for d in cs)]

    free = usable(view)
    sib_codes = [r2.get("cat_nr") for r2 in view.rows if r2 is not row and r2.get("table_bbox") == tb and r2.get("cat_nr")]

    def or_sibling(c: Cand, why: str, rule: str) -> Pick:
        """A small unlabelled photo (the tool in use) gives way to the much larger picture labelled for a product
        of the same table (G6P takes the G7P gun, not the "push straight" photo, p48)."""
        sib = [(x, t, s) for x in view.cands if not between(view, x) for t in set(view.tags(x)) if re.search(r"[\d/\-]", t)
               for s in sib_codes if names(t, s)]
        if sib:
            x, t, s = max(sib, key=lambda z: z[0]["area"])
            if x["area"] >= 2 * c["area"]:
                return x, "product_family", (f"picture labelled {t}, another product of the same table ({s}; a related "
                                             "product: this one is not pictured in the catalogue)"), rule
        return c, "product_family", why, rule

    # e. block: the table's own column, from the table above it down to its bottom
    zone = None  # (left, right, top) of the table's own block, for rule f too
    if tb:
        mates = sorted([t for t in view.tables if min(t[3], tb[3]) - max(t[1], tb[1]) > 0.3 * min(t[3] - t[1], tb[3] - tb[1])],
                       key=lambda t: t[0])
        i = next((k for k, t in enumerate(mates) if abs(t[0] - tb[0]) < 1 and abs(t[1] - tb[1]) < 1), None)
        if i is not None:
            mid = page.rect.width / 2
            if len(mates) == 2 and (mates[0][0] + mates[0][2]) / 2 < mid < (mates[1][0] + mates[1][2]) / 2:
                # two blocks side by side: the page's two columns (a block's photo may sit by the column edge)
                left, right = (0.0, mid) if i == 0 else (mid, page.rect.width)
            else:
                left = 0.0 if i == 0 else (mates[i - 1][2] + mates[i][0]) / 2
                right = page.rect.width if i == len(mates) - 1 else (mates[i][2] + mates[i + 1][0]) / 2
            tops = [t[3] for t in view.tables if t[3] <= tb[1] + 2 and min(t[2], right) - max(t[0], left) > 10]
            top = max(tops) if tops else HEADER
            zone = (left, right, top)
            pics = [c for c in free if left <= _mid(c)[0] <= right and top < _mid(c)[1] <= tb[3]]
            ch = _choose(pics)
            if ch:
                return or_sibling(ch[0], _pick_text(ch[0], ch[1], "printed beside or above this product's table, "
                                                                  "with no other table between"), "e")
            if kit and pics:
                # a kit pictured as its parts side by side (the gun and its attachments, p347): its largest part
                c = max(pics, key=lambda p: p["area"])
                return c, "product_family", (f"the largest of {len(pics)} pictures printed in this kit's own block (the "
                                             "kit's parts, printed side by side)"), "e"

    # f. section (image_sections rules 2 and 7) among pictures not labelled for another product
    title = titles.title_for(page_number, tb, catalog_label, code) if tb else None
    if title and tb:
        own = [code]
        others = [k for k in view.codes if k != code]
        sp = section_picture(tb, title, free, view.tables, titles, page_number, own, sib_codes, others, views=True)
        if sp:
            c, why = sp
            main = main_section_picture(c, title, free, titles, page_number, others, table_bbox=tb)
            if main:
                c, why = main
            # never a picture from another column while the table's own block has a picture of its own (labelled
            # or captioned for another product: the hoses, p71, not the "Incorrect / Correct" diagram beside them)
            inside = lambda p: zone[0] <= _mid(p)[0] <= zone[1] and zone[2] < _mid(p)[1] <= tb[3]
            if not (zone and not inside(c) and any(inside(p) for p in view.cands if p["area"] >= SIZE_MIN)):
                return or_sibling(c, why, "f")

    # g. one table on the page
    if len(view.tables) == 1:
        ch = _choose(free)
        if ch:
            return or_sibling(ch[0], _pick_text(ch[0], ch[1], "on a page with one ordering table, not labelled "
                                                              "for another product"), "g")

    # h. page turn
    info = titles.page(page_number)
    if prev and not (info and info[1]) and not prev.rows and not any(_mid(c)[1] < (tb[1] if tb else 0) for c in free):
        if any(tag_match(t, code) for t in prev.tabs):
            ch = _choose(usable(prev))
            if ch:
                tab = next(t for t in prev.tabs if tag_match(t, code))
                return ch[0], "product_family", (f"{'the only' if ch[1] == 1 else 'the clearly largest'} picture of PDF page "
                                                 f"{page_number - 1}, the page before this table (no table of its own), "
                                                 f"under the tab {tab} its code begins with"), "h"

    # i. the same model in another size
    mine = size_of(code)
    if mine:
        found = []
        for v, n in views:
            for c in v.cands:
                for tag in v.tags(c):
                    other = size_of(tag) if tag != code else None
                    if other and other[0] == mine[0]:
                        found.append((abs(other[1] - mine[1]), -c["area"], tag, c, n))
        if found:
            _, _, tag, c, n = min(found, key=lambda f: (f[0], f[1]))
            where = "" if n == page_number else f" (PDF page {n})"
            return c, "product_family", (f"picture labelled {tag}{where}, the same model in another size; this size is not "
                                         "pictured in the catalogue"), "i"

    # l (before j). A family continued: on a page without pictures under a title "... (continued)", the picture
    # on the family's first page captioned with this product's table section ("STAINLESS STEEL FITTINGS") or with
    # the shape its description begins with ("Straight", "45°": "Grease Fitting Angled - 45°", p78 for p80-81).
    m = re.fullmatch(r"(.+?)\s*\(continued\)", title["text"], re.I) if title else None
    if m and family_view is not None and not view.cands:
        for back in range(1, 5):
            n0 = page_number - back
            info0 = titles.page(n0)
            if not (info0 and any(b["text"] == m.group(1) for b in info0[1])):
                continue
            fv = family_view(n0)
            desc = (row.get("column_specs") or {}).get("DESCRIPTION") or row.get("description") or ""
            ang = re.match(r"\s*(\d+)\s*°", desc)
            shape = [ang.group(1)] if ang else (["straight"] if re.match(r"\s*straight\b", desc, re.I) else None)
            for ph, what in ((_words_of(row.get("table_section") or ""), "table section"), (shape, "shape")):
                if not ph:
                    continue
                hits = [c for c in fv.cands if any(set(ph) <= ws and len(ws - set(ph)) <= 4 for ws in fv.caption_sets(c))]
                if len(hits) == 1:
                    return hits[0], "product_family", (f"the picture captioned with this product's {what} (“{' '.join(ph)}”) "
                                                       f"on PDF page {n0}, where the “{m.group(1)}” family begins; this "
                                                       "product is not pictured on its own page"), "l"
            break

    # j. last resort (image_sections rule 10 without c; a family continued only on a page without pictures)
    lr = last_resort_picture(row, view.rows, title, view.cands, view.tables, titles, page_number,
                             [k for k in view.codes if k != code], family_cands, parts="abe" if view.cands else "abde")
    if lr:
        return lr[0], "product_family", lr[1], "j"

    # k. a related product of the same table: the picture labelled (also beside it) for another product of the
    # table, the one whose code shares most of this code's beginning (GFD/PA/1/B takes GFD/PP, p76), then most of
    # its description's words (DEFP/220A, "220V AC", takes DEFP/115, "115V AC", not DEFP/12, "12V DC", p241)
    common = lambda a, b: next((i for i, (x, y) in enumerate(zip(a, b)) if x != y), min(len(a), len(b)))
    desc_of = lambda r: set(_words_of(" ".join(str(v) for v in list((r.get("column_specs") or {}).values())
                                               + [r.get("description") or ""])))
    by_code = {r2.get("cat_nr"): r2 for r2 in view.rows}
    shared = lambda s: len(desc_of(row) & desc_of(by_code.get(s, {})))
    # (rows that both print a description must share a word of it: a 220 V AC pump never takes the 12 V DC one)
    alike = lambda s: shared(s) > 0 or not (desc_of(row) and desc_of(by_code.get(s, {})))
    # (only a sister of the same table section, or one sharing the code's whole first part: never a coupler of
    # another style, p351)
    first = len(re.split(r"[-/]", code)[0]) + 1
    kin = lambda s: common(code, s) >= first or bool(row.get("table_section") and
                                                     by_code.get(s, {}).get("table_section") == row.get("table_section"))
    sib = [(common(code, s), shared(s), -view.label_distance(x, t), x["area"], t, s, x) for x in view.cands
           if SIZE_MIN <= x["area"] < PAGE_SHARE * view.area and not between(view, x)
           for t in set(view.tags(x)) if re.search(r"[\d/\-]", t) for s in sib_codes if names(t, s) and kin(s) and alike(s)]
    if sib:
        _, _, _, _, t, s, x = max(sib, key=lambda z: z[:4])
        return x, "product_family", (f"picture labelled {t}, another product of the same table ({s}; a related "
                                     "product: this one is not pictured in the catalogue)"), "k"
    return None
