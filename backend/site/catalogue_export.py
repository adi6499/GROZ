"""Build the website's catalogue data from the extraction dataset.

Read-only with respect to the dataset: `output_v2/extracted_products.json` is never modified. The
output (`site/data/catalogue.json`) is a presentation view of the same records:

- Every value comes from the record. Nothing is filled in; absent fields are simply absent.
- Category and brand are catalogue-level facts (which PDF a record was extracted from).
- Only images whose association is `direct_product` or `product_family` are shown; `unresolved`
  candidates are never presented as a product's image.
- Fields that a pending, not-yet-approved extraction-rule correction would change (listed in
  `review/preview_*.csv`) are withheld and marked "under review" instead of showing a value that is
  known to be in question. Formatting-only differences (e.g. ° vs ˚) are not withheld.
- Verification status and editorial review notes are passed through unchanged.
- Each product's display title is the title printed for its ordering table, read from the PDF in the
  catalogue's title type (`backend/site/titles.py`), with the rule and page it came from. The
  extracted heading (`sub_title`) is kept alongside it, and every difference between the two is
  listed in `review/display_titles.csv`.
"""

import csv
import glob
import hashlib
import json
import os
import re
from collections import Counter
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Tuple

import pymupdf

from ..extractor import price_list
from ..review import verification
from .titles import TitleReader, relation

DATASET = os.path.join("output_v2", "extracted_products.json")
SITE_DATA = os.path.join("site", "data", "catalogue.json")
# Extracted batches awaiting the owner's approval: (batch file, image folder), shown only in the local
# preview (site/data/catalogue.preview.json, never deployed). None at the moment: batch_3_fluid (Fluid
# Handling CC-07 / FUEL CAT 400) was previewed from output_preview_fluid/ and approved on 21 Oct 2026;
# batch_4_pricelist (GROZ Industrial Price List 2026) from output_preview_pricelist/, approved on 14 Dec 2026.
PREVIEW_DATASETS: Tuple[Tuple[str, str], ...] = ()
PREVIEW_SITE_DATA = os.path.join("site", "data", "catalogue.preview.json")

# The price list (14 Dec 2026, owner: show the MRP on the site and in the quote emails). Its prices are attached to
# every product whose CAT NR. it prints. PRICE_LISTS is what catalogue.json carries (approved 14 Dec 2026: "YES PUT IT
# LIVE"); PREVIEW_PRICE_LISTS what the local preview carries. The PDF is not in git: the site data is built on the
# PC that has it, and the build stops (rather than dropping every price) when it is missing.
PL_PDF = "GROZ_Industrial_Price_List_2026.pdf"
PL_PAGES = tuple(range(4, 41))  # the product pages (1-3: cover and introduction; 41-42: contacts and terms)
PL_TITLE = "GROZ Industrial Price List 2026"
# Where the price list is sold: it is printed "for circulation in India and SAARC nations". The site tags every
# product it prices "India" (the owner, 14 Dec 2026: "put India tag if it's there in India").
PL_MARKET = "India"
PL_NOTE = ("MRP in Indian rupees, inclusive of all taxes and duties, from the GROZ Industrial Price List 2026 "
           "(revised MRP, August 2026; effective from April 2026, for circulation in India and SAARC nations). "
           "Prices are subject to change; those ruling on the date of dispatch apply.")
PRICE_LISTS: Tuple[str, ...] = (PL_PDF,)
PREVIEW_PRICE_LISTS: Tuple[str, ...] = (PL_PDF,)

# The GROZ Power Tools catalogue (Cordless & Corded, December 2026; batch_5_powertools, 18 Dec 2026). Published like
# the other catalogues.
PT_PDF = "GROZ_Power_Tools_2026.pdf"
PT_TITLE = "GROZ Power Tools 2026"
# Codes a catalogue prints differently from the price list, for the same product: the catalogue's code -> the price
# list's. The Power Tools catalogue (Dec 2026) prints the 400 Nm impact wrench as BIW/1-2/400X/... ("400 NM
# (X-RANGE)"), the price list (Aug 2026) as BIW/1-2/400/...: the same 1/2" drive, 400 Nm, 20V 4000 mAh battery and
# the same 1-battery (L1) / 2-battery (L2) kits. The catalogue's product is shown with the price list's MRP.
PRICE_ALIASES: Dict[str, str] = {
    "BIW/1-2/400X/20-4/L1/EU": "BIW/1-2/400/20-4/L1/EU",
    "BIW/1-2/400X/20-4/L2/EU": "BIW/1-2/400/20-4/L2/EU",
}
PRICES = os.path.join("site", "data", "prices.json")       # MRP by product id, read by site/quote.php
PRICE_REPORT = os.path.join("review", "price_list_2026.csv")  # every price-list row and where it went
PREVIEW_GLOB = os.path.join("review", "preview_*.csv")
TITLE_REVIEW = os.path.join("review", "display_titles.csv")
# Clear WebP copies of the pictures the site shows (tools/build_display_images.py): full/ for product
# details, thumb/ for cards and lists. The dataset PNGs stay the extraction's evidence.
DISPLAY_IMAGES = os.path.join("site", "img")
DISPLAY_MANIFEST = os.path.join(DISPLAY_IMAGES, "manifest.json")  # how each copy was enlarged: ai / smooth / resized


def display_methods() -> Dict[str, str]:
    try:
        with open(DISPLAY_MANIFEST, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

# Catalogue-level facts: which category a catalogue covers and whose brand it carries.
CATALOGUES: Dict[str, Dict[str, str]] = {
    "Estwing_Hammer_E-03_Interactive_1.pdf": {
        "category": "Striking Tools", "brand": "Estwing", "title": "Estwing Hammers E-03",
        "art": "sledge", "blurb": "Sledgehammers, mallets, axes & bars"},
    # The Hand Tool catalogue; its printed cover reads "Workshop Tools", code CB-05 (batch_3_striking:
    # its hammer pages, 24 Nov 2026; batch_3_workshop: the rest, 27 Nov 2026). Several categories: each
    # product's comes from the catalogue's chapters (HT_SECTIONS below).
    "Hand_Tool_Catalogue_low_res_with_cover.pdf": {
        "category": "Striking Tools", "brand": "GROZ", "title": "GROZ Workshop Tools CB-05",
        "art": "sledge", "blurb": "Hand tools, sockets, wrenches, torque tools, vices & more"},
    "GROZ_LIGHTING_GL-10_1.pdf": {
        "category": "LED Worklights", "brand": "GROZ", "title": "GROZ Lighting GL-10",
        "art": "light", "blurb": "Worklights, floodlights & inspection lamps"},
    "Precision_Catalogue_CA_03.pdf": {
        "category": "Precision Tools", "brand": "GROZ", "title": "GROZ Precision CA-03",
        "art": "measure", "blurb": "Measuring tools & machine accessories"},
    "tools_storage.pdf": {
        "category": "Tool Storage", "brand": "GROZ", "title": "GROZ Tool Storage",
        "art": "storage", "blurb": "Cabinets, tool boxes & workbenches"},
    # Several categories: each product's comes from the catalogue's own contents sections (below).
    "Fluid_Handling_Catalogue_spread.pdf": {
        "category": "Greasing Equipment", "brand": "GROZ", "title": "GROZ Fluid Handling CC-07",
        "art": "grease", "blurb": "Lubrication, fuel & DEF, drum and air handling"},
    "FUEL.pdf": {
        "category": "Fuel & DEF Handling", "brand": "GROZ", "title": "GROZ Fuel Equipment CAT 400",
        "art": "fuel", "blurb": "Fuel pumps, meters, nozzles & filters"},
    # The Power Tools catalogue (December 2026, batch_5_powertools): its cordless chapters are Cordless Tools, the
    # corded ones Corded Power Tools (category_for).
    PT_PDF: {
        "category": "Corded Power Tools", "brand": "GROZ", "title": PT_TITLE,
        "art": "drill", "blurb": "Cordless impact wrenches & drill driver, grinders, hammers, drills, cutters, blower & heat gun"},
    # The price list: the products no catalogue prints (cordless tools, new lights, DEF kits ...). Its PDF is a
    # dealer copy for India and SAARC nations, so it is not published: no link to it (`public` False).
    PL_PDF: {
        "category": "Other", "brand": "GROZ", "title": PL_TITLE,
        "art": "drill", "blurb": "Products from GROZ's newest price list that no catalogue here prints", "public": False},
}
CATALOGUE_ORDER = ("tools_storage.pdf", "GROZ_LIGHTING_GL-10_1.pdf", "Hand_Tool_Catalogue_low_res_with_cover.pdf",
                   "Precision_Catalogue_CA_03.pdf", "Fluid_Handling_Catalogue_spread.pdf", "FUEL.pdf", PT_PDF, PL_PDF)

# Catalogues whose records stay in the dataset but are not shown on the website, with the reason.
LEFT_OUT: Dict[str, str] = {
    "Estwing_Hammer_E-03_Interactive_1.pdf": "replaced on the website by GROZ's own hammers (Workshop Tools CB-05, batch_3_striking), "
            "as Mitul's groz.tools checklist asked (24 Nov 2026); the batch_2 records are kept unchanged",
}

# Every category the site shows, in this order, with its tile picture and description (presentation).
CATEGORY_INFO: Dict[str, Tuple[str, str]] = {
    "Tool Storage": ("storage", "Cabinets, tool boxes & workbenches"),
    "LED Worklights": ("light", "Worklights, floodlights & inspection lamps"),
    "Striking Tools": ("sledge", "Hammers, mallets, axes, punches, chisels & bars"),
    # Workshop Tools CB-05 chapters (27 Nov 2026)
    "Hacksaw Frames & Blades": ("sledge", "Hacksaw, junior, fret & coping saw frames and blades"),
    "Vices & Clamps": ("sledge", "Bench, mechanic's, drill press & hand vices, G clamps"),
    "Woodworking Tools": ("sledge", "Bench planes, woodworking vices & clamps"),
    "Spanners & Wrenches": ("sledge", "Ratcheting, open end, slogging, box, wheel & adjustable wrenches"),
    "Pliers & Cutters": ("sledge", "Pliers, pipe & tubing cutters, knives"),
    "Measuring & Marking": ("measure", "Measuring wheel, calipers, dividers, squares, compasses & rules"),
    "Taps, Dies & Holders": ("sledge", "Tap & die sets, hand taps, dies, wrenches & stock holders"),
    "Specialty Hand Tools": ("sledge", "Riveters, grommet kits, paint mixers & scratch awls"),
    "Automotive Tools & Accessories": ("storage", "Pry bars, pullers, jacks, hex keys, screwdrivers & more"),
    "Sockets & Accessories": ("storage", "Hand & impact sockets, ratchet handles, socket sets"),
    "Torque Tools": ("storage", "Torque wrenches, adaptors & multipliers"),
    "Impact & Ratchet Wrenches": ("air", "3/8\", 1/2\", 3/4\" & 1\" impact wrenches and ratchet wrenches"),
    "Precision Tools": ("measure", "Measuring tools & machine accessories"),
    "Greasing Equipment": ("grease", "Grease guns, pumps, couplers, fittings & accessories"),
    "Oiling Equipment": ("grease", "Oil pumps, dispensers, meters, control guns, cans & funnels"),
    "Hose Reels": ("grease", "Metal hose reels for grease, oil, air & water"),
    "Waste Oil Handling": ("grease", "Waste oil pumps, drains, extractors & drain pans"),
    "Drum Handling": ("grease", "Drum dollies, trolleys, cradles, taps & bung tools"),
    "Fuel & DEF Handling": ("fuel", "Fuel & DEF pumps, meters, nozzles, filters & hoses"),
    "Air Handling": ("air", "Regulators, filters, lubricators, blow guns, couplers & tyre gauges"),
    "Battery Grease Guns": ("drill", "Battery powered & rechargeable grease guns"),
    "Cordless Tools": ("drill", "Cordless drill drivers & impact wrenches, batteries & chargers"),
    "Corded Power Tools": ("drill", "Angle grinders, rotary & demolition hammers, drills, cutters, blower & heat gun"),
}

# The price list's printed sections (9 pt headings and orange chapter labels) and the category each is filed under.
PL_SECTIONS: Dict[str, str] = {
    "CORDLESS TOOLS": "Cordless Tools",
    "STRIKING TOOLS": "Striking Tools",
    "IMPACT & RATCHET WRENCHES": "Impact & Ratchet Wrenches",
    "TOOL STORAGE & ASSORTMENTS": "Tool Storage",
    "TORQUE TOOLS": "Torque Tools",
    "AUTOMOTIVE TOOLS & ACCESSORIES": "Automotive Tools & Accessories",
    "IMPACT SOCKETS": "Sockets & Accessories",
    "LED WORKLIGHTS": "LED Worklights", "FLASHLIGHTS": "LED Worklights", "HEADLAMPS": "LED Worklights",
    "FLOODLIGHTS": "LED Worklights", "LED LIGHT BARS": "LED Worklights",
    "FLUID HANDLING EQUIPMENT": "Greasing Equipment",
    "OILING EQUIPMENT": "Oiling Equipment",
    "HOSE REELS": "Hose Reels",
    "WASTE OIL HANDLING": "Waste Oil Handling",
    "FUEL HANDLING EQUIPMENT": "Fuel & DEF Handling", "DEF HANDLING EQUIPMENT": "Fuel & DEF Handling",
    "SPECIALITY PUMPS": "Fuel & DEF Handling",
    "DRUM HANDLING": "Drum Handling",
    "AIR LINE ACCESSORIES": "Air Handling",
}

# Fluid Handling CC-07: the sections of its contents pages (pages 4-7), by printed page.
FH_PDF = "Fluid_Handling_Catalogue_spread.pdf"
FH_SECTIONS: Tuple[Tuple[int, int, str], ...] = (
    (8, 125, "Greasing Equipment"),      # I   GREASING EQUIPMENT AND ACCESSORIES
    (126, 199, "Oiling Equipment"),      # II  OILING EQUIPMENT AND ACCESSORIES
    (200, 203, "Hose Reels"),            # III METAL HOSE REELS
    (204, 219, "Waste Oil Handling"),    # IV  WASTE OIL HANDLING
    (220, 297, "Fuel & DEF Handling"),   # V   FUEL HANDLING (with DEF)
    (298, 310, "Drum Handling"),         # VI  DRUM HANDLING
    (311, 999, "Air Handling"),          # VII AIR HANDLING
)


# Workshop Tools CB-05: the chapters of its contents pages (pages 4-6), by printed page (physical page =
# printed page + 2). The tool storage chapter shares the Tool Storage category of the tool storage catalogue.
HT_PDF = "Hand_Tool_Catalogue_low_res_with_cover.pdf"
HT_SECTIONS: Tuple[Tuple[int, int, str], ...] = (
    (1, 74, "Striking Tools"),                    # I    STRIKING TOOLS (hammers ... punches, chisels, bars)
    (75, 86, "Hacksaw Frames & Blades"),          # II   HACKSAW FRAMES & BLADES
    (87, 96, "Vices & Clamps"),                   # III  VICES & CLAMPS
    (97, 109, "Woodworking Tools"),               # IV   WOODWORKING TOOLS
    (110, 132, "Automotive Tools & Accessories"), # V    AUTOMOTIVE TOOLS & ACCESSORIES
    (133, 154, "Sockets & Accessories"),          # VI   SOCKETS & ACCESSORIES
    (155, 169, "Impact & Ratchet Wrenches"),      # VII  IMPACT & RATCHET WRENCHES
    (170, 178, "Torque Tools"),                   # VIII TORQUE TOOLS
    (179, 195, "Tool Storage"),                   # IX   TOOL STORAGE
    (196, 204, "Spanners & Wrenches"),            # X    SPANNERS & WRENCHES
    (205, 219, "Pliers & Cutters"),               # XI   PLIERS & CUTTERS
    (220, 229, "Measuring & Marking"),            # XII  MEASURING & MARKING
    (230, 239, "Taps, Dies & Holders"),           # XIII TAPS, DIES & HOLDERS
    (240, 999, "Specialty Hand Tools"),           # XIV  SPECIALTY HAND TOOLS
)


def category_for(r: Dict[str, Any], title: Optional[str]) -> str:
    """A product's category: its catalogue's, or for CC-07 and CB-05 the contents section (chapter) its
    printed page is in.
    Grease guns whose printed title names a battery are Battery Grease Guns (GROZ lists them under
    Power Tools; owner's choice, 21 Oct 2026)."""
    cat = CATALOGUES.get(r["source_pdf"], {"category": "Other"})["category"]
    if r["source_pdf"] == FH_PDF:
        m = re.match(r"\d+", str(r.get("catalog_page_label") or ""))
        printed = int(m.group()) if m else 0
        cat = next((name for lo, hi, name in FH_SECTIONS if lo <= printed <= hi), cat)
        if title and re.search(r"battery", title, re.I) and re.search(r"grease gun", title, re.I):
            cat = "Battery Grease Guns"
    elif r["source_pdf"] == HT_PDF:
        m = re.match(r"\d+", str(r.get("catalog_page_label") or ""))
        printed = int(m.group()) if m else int(r.get("physical_page_number") or 0) - 2
        cat = next((name for lo, hi, name in HT_SECTIONS if lo <= printed <= hi), cat)
    elif r["source_pdf"] == PT_PDF:
        cordless = (r.get("specifications") or {}).get("catalogue_section") == "CORDLESS"
        cat = "Cordless Tools" if cordless else "Corded Power Tools"
    elif r["source_pdf"] == PL_PDF:
        cat = PL_SECTIONS.get((r.get("specifications") or {}).get("catalogue_section"), "Other")
        if title and re.search(r"battery", title, re.I) and re.search(r"grease gun", title, re.I):
            cat = "Battery Grease Guns"
    return cat

SPEC_LABELS: Dict[str, str] = {
    "variant_label": "Variant (printed column)",
    "table_description": "Description (printed in table)",
    "table_caption": "Table caption (printed)",
    "diameter": "Diameter",
    "lumens": "Light output (lumens)", "beam_distance": "Beam distance", "beam_angle": "Beam angle",
    "run_time": "Run time", "battery": "Battery", "led_type": "LED type", "ip_rating": "IP rating",
    "ik_rating": "IK rating", "plug_type": "Plug type", "power_source": "Power source",
    "overall_load_capacity": "Overall load capacity", "drawer_load_capacity": "Drawer load capacity",
    "net_weight": "Net weight", "steel_gauge": "Steel gauge", "series": "Series",
    "no_of_drawers": "Number of drawers", "top_options": "Top option", "colour": "Colour",
    "head_weight": "Head weight", "weight": "Weight", "overall_length": "Overall length", "length": "Length",
    "handle_length": "Handle length", "spring_steel_bars": "Spring steel bars",
    "price_list_heading": "Spare part for (printed heading)",
    "accessories_included": "Accessories included", "applications": "Applications",
}
# Long lists go after the measured specifications (power, speed, capacity), which come first on a card.
SPEC_LAST = ("accessories_included", "applications")
SPEC_ORDER = [k for k in SPEC_LABELS if k not in SPEC_LAST]


def spec_rank(key: str) -> Tuple[int, str]:
    """Where a specification is listed: the known ones in SPEC_LABELS order, then the printed labels (A-Z), then
    the long lists (SPEC_LAST)."""
    if key in SPEC_LAST:
        return len(SPEC_ORDER) + 1 + SPEC_LAST.index(key), key
    return (SPEC_ORDER.index(key) if key in SPEC_ORDER else len(SPEC_ORDER)), key
# Kept in the record (where it was printed) but not listed as a specification: the price list section decides the
# product's category; title_page is the page a run-on block's heading is printed on (its title's evidence).
HIDDEN_SPECS = {"catalogue_section", "title_page"}

EVIDENCE_LABELS = {
    "direct_product": "Catalogue image labelled with this product's code",
    "product_family": "Product-family image (shared by related variants)",
}
STATUS_LABELS = {
    "verified": "Verified",
    "unverified": "Not yet verified",
    "needs_review": "Needs review",
}


# Abbreviations and units kept in capitals when a printed column label is shown in sentence case.
KEEP_CAPS = {"PSI", "BAR", "LPM", "GPM", "CFM", "BSP", "BSPT", "NPT", "ID", "OD", "I.D.", "O.D.", "US", "UK", "EU",
             "AU", "AC", "DC", "DEF", "GROZ", "FRL", "LI-ION", "SAE", "UNF", "NBR", "PTFE", "L", "W", "H", "D", "D1", "D2"}


def spec_label(key: str) -> str:
    """How a specification is labelled on the site. Printed column labels (rules 3.0.0 keys keep the
    printed capitals) are shown in sentence case, with units and abbreviations as printed."""
    if key in SPEC_LABELS:
        return SPEC_LABELS[key]
    if key == key.lower():
        return key.replace("_", " ").capitalize()
    out = []
    for i, word in enumerate(key.split("_")):
        core = word.strip("()*,")
        if core.upper() in KEEP_CAPS or "°" in core or any(ch.isdigit() for ch in core) or core != core.upper():
            out.append(word)
        else:
            out.append(word.lower())
    text = " ".join(out)
    return text[:1].upper() + text[1:]


def record_id(r: Dict[str, Any]) -> str:
    stem = re.sub(r"[^a-z0-9]+", "-", os.path.splitext(r["source_pdf"])[0].lower()).strip("-")
    code = re.sub(r"[^A-Za-z0-9]+", "-", r.get("cat_nr") or "na").strip("-")
    return f"{stem}-p{r['physical_page_number']}-{code}-{r.get('ord_nr') or 'na'}"


def heading_text(r: Dict[str, Any]) -> Optional[str]:
    """The catalogue heading printed with the product, verbatim (whitespace collapsed).

    Estwing headings are followed by a bullet list on the same line ("SLEDGE HAMMERS • Forged ..."):
    only the part before the first bullet is the heading.
    """
    t = re.sub(r"\s+", " ", r.get("sub_title") or "").strip()
    if not t:
        return None
    if r["source_pdf"].startswith("Estwing"):
        t = t.split("•")[0].strip(" -–")
    return t or None


def _same_ignoring_format(a: str, b: str) -> bool:
    norm = lambda s: re.sub(r"\s+", " ", (s or "").replace("˚", "°")).strip()
    return norm(a) == norm(b)


def load_pending_corrections(pattern: str = PREVIEW_GLOB) -> Dict[Tuple[str, int, str, str], str]:
    """Fields a not-yet-applied extraction-rule correction would change: {(pdf, page, cat_nr, key): file}."""
    out = {}
    for path in sorted(glob.glob(pattern)):
        with open(path, encoding="utf-8-sig", newline="") as f:
            for row in csv.DictReader(f):
                field = row.get("field") or ""
                if not field.startswith("specifications.") or row.get("change") not in ("spec changed", "spec removed"):
                    continue
                if row["change"] == "spec changed" and _same_ignoring_format(row["legacy_value"], row["new_value"]):
                    continue
                key = (row["source_pdf"], int(row["page"]), row["cat_nr"], field.split(".", 1)[1])
                out[key] = os.path.basename(path)
    return out


def _image(r: Dict[str, Any], base: str = "output_v2", methods: Optional[Dict[str, str]] = None) -> Optional[Dict[str, Any]]:
    for im in r.get("images") or []:
        if im.get("association_type") in EVIDENCE_LABELS:
            stem = os.path.splitext(os.path.basename(im["file_path"]))[0]
            copies = all(os.path.isfile(os.path.join(DISPLAY_IMAGES, k, stem + ".webp")) for k in ("full", "thumb"))
            return {  # paths relative to the site's pages (site/index.html, site/flipbook.html)
                **({"src": f"img/full/{stem}.webp", "thumb": f"img/thumb/{stem}.webp"} if copies
                   else {"src": f"../{base}/" + im["file_path"].replace("\\", "/")}),
                # enlarged with Real-ESRGAN (tools/build_display_images.py --ai): the site says so
                **({"enlarged": "ai"} if copies and (methods or {}).get(stem) == "ai" else {}),
                "evidence": im["association_type"],
                "evidence_label": EVIDENCE_LABELS[im["association_type"]],
                "evidence_detail": im.get("evidence"),
            }
    return None


def _review_overlay(r: Dict[str, Any], decision: Tuple[Optional[str], Optional[Dict[str, Any]]]):
    """Status, status label, extra notes and verification info from a person's decision.

    Verified: only while the values still match the verified fingerprint. Flagged: needs review,
    with the reviewer's comment as a note. Stale or no decision: the dataset's own status."""
    state, entry = decision
    status = r["verification_status"]
    extra_notes: List[Dict[str, Any]] = []
    info = None
    if state in ("verified", "flagged"):
        info = {"state": state, "reviewer": entry["reviewer"], "at": entry["at"]}
        if state == "verified":
            status = "verified"
        else:
            status = "needs_review"
            extra_notes.append({"field": ", ".join(entry.get("fields") or []) or "record", "published_value": "",
                                "issue": f"Flagged by {entry['reviewer']} on {entry['at'][:10]}: {entry.get('comment', '')}",
                                "status": "flagged by reviewer"})
    return status, STATUS_LABELS.get(status, status), extra_notes, info


def export_record(r: Dict[str, Any], pending: Dict[Tuple[str, int, str, str], str],
                  printed_title: Optional[Dict[str, Any]] = None,
                  decision: Tuple[Optional[str], Optional[Dict[str, Any]]] = (None, None),
                  image_base: str = "output_v2", display: Optional[Dict[str, str]] = None) -> Dict[str, Any]:
    cat = CATALOGUES.get(r["source_pdf"], {"category": "Other", "brand": "", "title": r["source_pdf"], "art": "tool"})
    status, status_label, review_notes, verified_info = _review_overlay(r, decision)
    specs_in = r.get("specifications") or {}
    specs, under_review = [], []
    for key in sorted(specs_in, key=spec_rank):
        value = specs_in[key]
        if value is None or value == "" or key in HIDDEN_SPECS:
            continue
        if (r["source_pdf"], r["physical_page_number"], r.get("cat_nr"), key) in pending:
            under_review.append({"key": key, "label": spec_label(key)})
            continue
        specs.append({"key": key, "label": spec_label(key), "value": str(value)})
    # Fields being removed by a pending correction (present in the dataset, value withheld above) are
    # listed as under review; fields a correction would add are not shown (not in the dataset).
    image = _image(r, image_base, display)
    unresolved = any(im.get("association_type") == "unresolved" for im in r.get("images") or [])
    return {
        "id": record_id(r),
        "cat_nr": r.get("cat_nr"),
        "ord_nr": r.get("ord_nr"),
        "model_code": r.get("product_name"),
        "title": printed_title["text"] if printed_title else None,
        "title_source": {k: printed_title[k] for k in ("rule", "pdf_page", "evidence")} if printed_title else None,
        "heading": heading_text(r),
        "heading_relation": relation(r.get("sub_title"), printed_title["text"] if printed_title else None),
        "category": category_for(r, printed_title["text"] if printed_title else None),
        "brand": cat["brand"],
        "catalogue": {"pdf": r["source_pdf"], "title": cat["title"],
                      "href": f"../{r['source_pdf']}#page={r['physical_page_number']}" if cat.get("public", True) else None},
        "page": r["physical_page_number"],
        "printed_page": r.get("catalog_page_label"),
        "dimensions_inch": r.get("dimensions_inch"),
        "dimensions_mm": r.get("dimensions_mm"),
        "box_qty": r.get("box_qty"),
        "specs": specs,
        # the description lines printed under the product's heading (price list products)
        **({"features": list(r["features"])} if r.get("features") else {}),
        "under_review": under_review,
        "image": image,
        "image_candidate_unconfirmed": image is None and unresolved,
        "status": status,
        "status_label": status_label,
        "verification": verified_info,
        "notes": [{"field": n.get("field_name"), "published_value": n.get("published_value"),
                   "issue": n.get("suspected_issue"), "status": n.get("review_status")}
                  for n in r.get("editorial_notes") or []] + review_notes,
        "source_row_text": r.get("source_row_text"),
    }


def fuel_duplicates(records: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """FUEL CAT 400 products also printed in Fluid Handling CC-07 (same ORD NR., or the same CAT NR. when
    no order number is printed): the site shows each product once, from CC-07, the fuller catalogue."""
    fh = [r for r in records if r["source_pdf"] == FH_PDF]
    ords = {r["ord_nr"] for r in fh if r.get("ord_nr")}
    cats = {r["cat_nr"] for r in fh if r.get("cat_nr")}
    return [r for r in records if r["source_pdf"] == "FUEL.pdf"
            and ((r.get("ord_nr") and r["ord_nr"] in ords) or (not r.get("ord_nr") and r.get("cat_nr") in cats))]


# Catalogues whose products the Workshop Tools CB-05 catalogue prints again (precision squares, dies stock,
# drill press vices; tool boxes): the site keeps the dedicated catalogue's product, already shown before.
WORKSHOP_REPRINTS_OF = ("Precision_Catalogue_CA_03.pdf", "tools_storage.pdf")


def workshop_repeats(records: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Workshop Tools CB-05 products the site shows once (27 Nov 2026): those also printed in the Precision
    CA-03 or Tool Storage catalogue (same ORD NR., or the same CAT NR. when no order number is printed), and
    those CB-05 prints more than once (same CAT NR. and ORD NR.: a knife's spare blades in two tables of
    p218 and again on p220), of which the first printing is shown."""
    ords = {r["ord_nr"] for r in records if r["source_pdf"] in WORKSHOP_REPRINTS_OF and r.get("ord_nr")}
    cats = {r["cat_nr"] for r in records if r["source_pdf"] in WORKSHOP_REPRINTS_OF and r.get("cat_nr")}
    out, seen = [], set()
    ht = sorted((r for r in records if r["source_pdf"] == HT_PDF), key=lambda r: r["physical_page_number"])
    for r in ht:
        key = (r.get("cat_nr"), r.get("ord_nr"))
        if (r.get("ord_nr") and r["ord_nr"] in ords) or (not r.get("ord_nr") and r.get("cat_nr") in cats) or key in seen:
            out.append(r)
        seen.add(key)
    return out


def price_list_repeats(records: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Price-list products that a catalogue on the site also prints (the same CAT NR.): the catalogue's product
    is shown (with the price list's MRP), the price list's record is not. Also a code the price list prints twice
    is shown once."""
    shown = {price_code(r.get("cat_nr")) for r in records if r["source_pdf"] != PL_PDF and r.get("cat_nr")}
    out, seen = [], set()
    for r in records:
        if r["source_pdf"] != PL_PDF:
            continue
        k = price_list.code_key(r.get("cat_nr"))
        if k in shown or k in seen:
            out.append(r)
        seen.add(k)
    return out


def price_list_title(r: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    """A price-list product's title, as printed (backend/extractor/price_list.py title_of)."""
    if not r.get("sub_title"):
        return None
    row_page = r["physical_page_number"]
    specs = r.get("specifications") or {}
    page = int(specs.get("title_page") or row_page)
    spare_of = specs.get("price_list_heading")
    if spare_of:
        evidence = (f"Printed in the product's own row under the SPARES heading of \"{spare_of}\" (PDF page {page} of the "
                    f"{PL_TITLE}).")
    elif page != row_page:
        evidence = (f"Heading printed above the product's block in the {PL_TITLE} (PDF page {page}); the block runs on to "
                    f"the next page, where the product's row is (PDF page {row_page}).")
    else:
        evidence = f"Heading printed above the product's row in the {PL_TITLE} (PDF page {page})."
    return {"text": r["sub_title"], "rule": "price list heading", "pdf_page": page, "evidence": evidence}


def power_tools_title(r: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    """A Power Tools catalogue product's title: its chapter title, as printed (backend/extractor/power_tools.py)."""
    if not r.get("sub_title"):
        return None
    page = int((r.get("specifications") or {}).get("title_page") or r["physical_page_number"])
    return {"text": r["sub_title"], "rule": "chapter title", "pdf_page": page,
            "evidence": f"Chapter title printed at the top of PDF page {page} of the {PT_TITLE} catalogue, whose ordering "
                        f"table lists this product."}


def price_code(cat_nr: Optional[str]) -> str:
    """The code a product's MRP is looked up under in the price list: its own CAT NR., or the price list's name for it
    (PRICE_ALIASES)."""
    k = price_list.code_key(cat_nr)
    return PRICE_ALIASES.get(k, k)


def read_prices(pdfs: Tuple[str, ...], pdf_root: str = ".") -> Tuple[List[price_list.PriceRow], Dict[str, price_list.PriceRow], Dict[str, Any]]:
    """(every price-list row, {code: row} of the codes with one price, conflicts) of the given price lists."""
    rows: List[price_list.PriceRow] = []
    for pdf in pdfs:
        if not os.path.isfile(os.path.join(pdf_root, pdf)):
            raise FileNotFoundError(f"{pdf} is not in this folder (it is not in git): the site data needs it for the "
                                    "prices. Copy the price list PDF here under that name, then build again.")
        with pymupdf.open(os.path.join(pdf_root, pdf)) as doc:
            rows += price_list.read_price_list(doc, PL_PAGES)
    index, conflicts = price_list.price_index(rows)
    return rows, index, conflicts


def price_of(row: price_list.PriceRow) -> Dict[str, Any]:
    return {"mrp": row.mrp, "moq": row.moq, "hsn": row.hsn, "gst": row.gst, "page": row.page, "list": PL_TITLE,
            "market": PL_MARKET}


def build(dataset_path: str = DATASET, preview_glob: str = PREVIEW_GLOB, pdf_root: str = ".",
          ledger_path: str = verification.LEDGER, extra: Tuple[Tuple[str, str], ...] = (),
          price_lists: Tuple[str, ...] = PRICE_LISTS) -> Dict[str, Any]:
    """The site data. `extra`: further datasets (path, image folder) shown with output_v2 (the local
    preview of batches awaiting approval, PREVIEW_DATASETS). `price_lists`: the price lists whose MRP is shown."""
    with open(dataset_path, "rb") as f:
        raw = f.read()
    sources = [(r, "output_v2") for r in json.loads(raw.decode("utf-8"))]
    for path, base in extra:
        with open(path, encoding="utf-8") as f:
            sources += [(r, base) for r in json.load(f)]
    left_out = Counter(r["source_pdf"] for r, _ in sources if r["source_pdf"] in LEFT_OUT)
    sources = [(r, b) for r, b in sources if r["source_pdf"] not in LEFT_OUT]
    dups = {id(r) for r in fuel_duplicates([r for r, _ in sources])}
    fuel_dups = [r for r, _ in sources if id(r) in dups]
    sources = [(r, b) for r, b in sources if id(r) not in dups]
    repeats = {id(r) for r in workshop_repeats([r for r, _ in sources])}
    sources = [(r, b) for r, b in sources if id(r) not in repeats]
    pl_repeat_records = price_list_repeats([r for r, _ in sources])
    pl_repeats = {id(r) for r in pl_repeat_records}
    sources = [(r, b) for r, b in sources if id(r) not in pl_repeats]
    # Price-list products that had their own page until a later catalogue printed them keep working links: old id ->
    # the catalogue product's id (site/assets/js/app.mjs opens the new one). So far: the cordless tools, shown from the
    # price list from 15 Dec 2026 and from the Power Tools catalogue since 18 Dec 2026. (Price-list rows that an older
    # catalogue already printed never had a page, so they are not listed.)
    by_price_code = {price_code(r.get("cat_nr")): record_id(r) for r, _ in sources
                     if r["source_pdf"] == PT_PDF and r.get("cat_nr")}
    moved = {record_id(r): by_price_code[price_code(r.get("cat_nr"))] for r in pl_repeat_records
             if price_code(r.get("cat_nr")) in by_price_code}
    records = [r for r, _ in sources]
    pending = load_pending_corrections(preview_glob)
    ledger = verification.load_ledger(ledger_path)
    reader = TitleReader(pdf_root)
    try:
        display = display_methods()
        items = [export_record(r, pending, price_list_title(r) if r["source_pdf"] == PL_PDF
                               else power_tools_title(r) if r["source_pdf"] == PT_PDF else reader.title_for(r),
                               verification.state_for(ledger, record_id(r), r), base, display)
                 for r, base in sources]
    finally:
        reader.close()
    review_counts = verification.summary(ledger, [(record_id(r), r) for r in records])
    ids = Counter(i["id"] for i in items)
    duplicates = [k for k, n in ids.items() if n > 1]
    if duplicates:
        raise ValueError(f"Record ids are not unique: {duplicates[:5]}")
    price_rows, prices, conflicts = read_prices(price_lists, pdf_root) if price_lists else ([], {}, {})
    for i in items:
        row = prices.get(price_code(i["cat_nr"])) if i["cat_nr"] else None
        if row is not None:
            i["price"] = price_of(row)
    by_cat = Counter(i["category"] for i in items)
    catalogues = []
    for pdf in CATALOGUE_ORDER:
        n = sum(1 for i in items if i["catalogue"]["pdf"] == pdf)
        if pdf in CATALOGUES and n:  # catalogues without products on the site are not listed
            c = CATALOGUES[pdf]
            cats = [name for name in CATEGORY_INFO if any(i["category"] == name and i["catalogue"]["pdf"] == pdf for i in items)]
            public = c.get("public", True)
            entry = {"pdf": pdf, "href": f"../{pdf}" if public else None, **{k: v for k, v in c.items() if k != "public"}, "records": n}
            if public and os.path.isfile(os.path.join(pdf_root, pdf)):  # shown next to links to the whole PDF
                entry["size_mb"] = round(os.path.getsize(os.path.join(pdf_root, pdf)) / 1e6, 1)
            if len(cats) > 1:
                entry["categories"] = cats
            catalogues.append(entry)
    return {
        "meta": {
            "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "dataset": dataset_path.replace("\\", "/"),
            "dataset_sha256": hashlib.sha256(raw).hexdigest(),
            "records": len(items),
            "verified": sum(1 for i in items if i["status"] == "verified"),
            "flagged_by_reviewer": review_counts["flagged"],
            "verification_stale": review_counts["stale"],
            "fields_under_review": sum(len(i["under_review"]) for i in items),
            "pending_correction_files": sorted({v for v in pending.values()}),
            "with_confirmed_image": sum(1 for i in items if i["image"]),
            "titles_by_rule": dict(sorted(Counter((i["title_source"] or {}).get("rule", "none") for i in items).items())),
            "heading_relations": dict(sorted(Counter(i["heading_relation"] for i in items).items())),
            "fuel_duplicates_left_out": len(fuel_dups),
            "workshop_repeats_left_out": len(repeats),
            "price_list_repeats_left_out": len(pl_repeats),
            "moved": dict(sorted(moved.items())),
            **({"prices": {"list": PL_TITLE, "currency": "INR", "market": PL_MARKET, "note": PL_NOTE, "rows": len(price_rows),
                           "codes_priced": len(prices), "codes_with_two_prices": sorted(conflicts),
                           "products_priced": sum(1 for i in items if i.get("price"))}} if price_lists else {}),
            "catalogues_left_out": {pdf: {"records": n, "why": LEFT_OUT[pdf]} for pdf, n in sorted(left_out.items())},
            **({"preview": {"datasets": [p.replace("\\", "/") for p, _ in extra]}} if extra else {}),
        },
        "categories": [{"name": name, "art": art, "blurb": blurb, "records": by_cat[name]}
                       for name, (art, blurb) in CATEGORY_INFO.items() if by_cat[name]],
        "catalogues": catalogues,
        "products": items,
    }


def write(data: Dict[str, Any], path: str = SITE_DATA) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        json.dump(data, f, ensure_ascii=False, separators=(",", ":"))
    os.replace(tmp, path)


TITLE_REVIEW_COLUMNS = ["source_pdf", "pdf_page", "printed_page", "cat_nr", "ord_nr", "relation",
                        "extracted_heading", "display_title", "title_rule", "title_pdf_page", "evidence"]


def title_review_rows(data: Dict[str, Any], dataset_path: str = DATASET) -> List[Dict[str, Any]]:
    """Every product whose display title is not identical to its extracted heading (for review)."""
    with open(dataset_path, encoding="utf-8") as f:
        raw_heading = {record_id(r): r.get("sub_title") for r in json.load(f)}
    rows = []
    for p in data["products"]:
        if p["heading_relation"] == "same":
            continue
        src = p["title_source"] or {}
        rows.append({"source_pdf": p["catalogue"]["pdf"], "pdf_page": p["page"], "printed_page": p["printed_page"] or "",
                     "cat_nr": p["cat_nr"] or "", "ord_nr": p["ord_nr"] or "", "relation": p["heading_relation"],
                     "extracted_heading": raw_heading.get(p["id"]) or "", "display_title": p["title"] or "",
                     "title_rule": src.get("rule", ""), "title_pdf_page": src.get("pdf_page", ""),
                     "evidence": src.get("evidence", "")})
    return rows


def write_title_review(data: Dict[str, Any], path: str = TITLE_REVIEW, dataset_path: str = DATASET) -> int:
    rows = title_review_rows(data, dataset_path)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=TITLE_REVIEW_COLUMNS)
        w.writeheader()
        w.writerows(rows)
    os.replace(tmp, path)
    return len(rows)


def write_prices(data: Dict[str, Any], path: str = PRICES) -> int:
    """The MRP of every priced product, by product id, for site/quote.php (the quote email shows the price list's
    MRP, never a price sent by the visitor's browser). Written even when empty, so the email never shows a stale
    price."""
    items = {p["id"]: {"mrp": p["price"]["mrp"], "moq": p["price"]["moq"]} for p in data["products"] if p.get("price")}
    meta = data["meta"].get("prices") or {}
    out = {"list": meta.get("list"), "currency": meta.get("currency"), "note": meta.get("note"), "items": items}
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        json.dump(out, f, ensure_ascii=False, separators=(",", ":"))
    os.replace(tmp, path)
    return len(items)


PRICE_REPORT_COLUMNS = ["page", "cat_nr", "mrp_printed", "moq", "hsn", "gst", "section", "heading", "group",
                        "on_the_site", "product_ids"]


def write_price_report(data: Dict[str, Any], price_lists: Tuple[str, ...], path: str = PRICE_REPORT, pdf_root: str = ".") -> int:
    """Every row of the price list and where its price went: the site's product(s) with that CAT NR. (a catalogue's
    product or a product added from the price list), or "not on the site"."""
    rows, _, conflicts = read_prices(price_lists, pdf_root)
    by_code: Dict[str, List[Dict[str, Any]]] = {}
    for p in data["products"]:
        if p.get("cat_nr"):
            by_code.setdefault(price_code(p["cat_nr"]), []).append(p)
    out = []
    for r in rows:
        k = price_list.code_key(r.cat_nr)
        hits = by_code.get(k, [])
        where = ("two different prices printed: no price shown" if k in conflicts
                 else "added from the price list" if any(h["catalogue"]["pdf"] == PL_PDF for h in hits)
                 else ", ".join(sorted({h["catalogue"]["title"] for h in hits})) if hits else "not on the site")
        out.append({"page": r.page, "cat_nr": r.cat_nr, "mrp_printed": r.mrp_printed, "moq": r.moq if r.moq is not None else "",
                    "hsn": r.hsn or "", "gst": r.gst or "", "section": r.section or r.chapter or "", "heading": r.heading or "",
                    "group": r.group or "", "on_the_site": where, "product_ids": " ".join(h["id"] for h in hits)})
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=PRICE_REPORT_COLUMNS)
        w.writeheader()
        w.writerows(out)
    os.replace(tmp, path)
    return len(out)
