"""The GROZ Power Tools catalogue (Cordless & Corded, December 2026; batch_5_powertools, rules 4.1.0): every CAT NR. of
its ordering tables becomes one product, with the values printed for it and a picture that says where it was printed
(backend/extractor/power_tools.py). Expected values were checked against the rendered pages."""

import json
import re

import pymupdf
import pytest

from backend.extractor import power_tools as pt
from backend.site.catalogue_export import PT_PDF, SITE_DATA, category_for, price_code

CODE_ON_PAGE = re.compile(r"\b[A-Z]{2,5}/[A-Z0-9][A-Z0-9\-/.]*\b")


@pytest.fixture(scope="module")
def chapters():
    with pymupdf.open(PT_PDF) as doc:
        return pt.read_catalogue(doc)


@pytest.fixture(scope="module")
def orders(chapters):
    return {o["code"]: (o, ch) for ch in chapters for o in ch.orders}


class _Extractor:
    """Stands in for ImageExtractor: records which picture each product was given."""
    def extract_page_product_images(self, page, pdf, pno, min_side, min_area, only):
        return [{"page": pno, "rect": tuple(only[0])}]

    def make_ref(self, cand, assoc, evidence, score):
        return {"page": cand["page"], "rect": cand["rect"], "assoc": assoc, "evidence": evidence}


@pytest.fixture(scope="module")
def pictures():
    out = {}
    with pymupdf.open(PT_PDF) as doc:
        for ch in pt.read_catalogue(doc):
            variants = next((t for t in ch.tables if t.name == "VARIANTS"), None)
            for o in ch.orders:
                pic = pt._picture_for(o, pt._variant_of(o, variants), ch, variants)
                out[o["code"]] = pic
    return out


@pytest.fixture(scope="module")
def site():
    with open(SITE_DATA, encoding="utf-8") as f:
        return json.load(f)


def test_every_ordering_code_is_read_once(chapters, orders):
    """Every CAT NR. printed in an ordering table is a product (codes printed as photo labels or table headers are
    the same codes), and no code is read twice."""
    with pymupdf.open(PT_PDF) as doc:
        printed = {c for p in doc for c in CODE_ON_PAGE.findall(p.get_text()) if not c.startswith("STEEL/")}
    assert len(chapters) == 15
    assert sum(len(ch.orders) for ch in chapters) == len(orders) == 32
    assert set(orders) == printed


@pytest.mark.parametrize("number, title, section, codes", [
    ("01", "Cordless Impact Wrenches", "CORDLESS", 8),
    ("02", 'Cordless Impact Drill Driver 13mm (1/2")', "CORDLESS", 2),
    ("03", "Angle Grinders", "CORDED", 6),
    ("04", "Angle Grinders Heavy Duty", "CORDED", 2),
    ("07", "Cut-Off Saw 355 mm", "CORDED", 1),
    ("12", "Demolition Hammer 7 Kg", "CORDED", 1),
    ("15", "Demolition Hammer 27 Kg", "CORDED", 1),
])
def test_chapters(chapters, number, title, section, codes):
    ch = next(c for c in chapters if c.number == number)
    assert (ch.title, ch.section, len(ch.orders)) == (title, section, codes)


@pytest.mark.parametrize("code, values", [
    ("ANG/4/760/S/GRZ", {"POWER (WATT)": "760", "DISC SIZE (INCH)": "4", "DISC SIZE (MM)": "107", "SPINDLE THREADS": "M10",
                         "SWITCH TYPE": "Side"}),
    ("ANG/5/950/S/GRZ", {"POWER (WATT)": "950", "DISC SIZE (INCH)": "5", "DISC SIZE (MM)": "127.5", "SPINDLE THREADS": "M14",
                         "SWITCH TYPE": "Side"}),
    ("MBC/5/1300/GRZ", {"POWER (WATT)": "1300", "BLADE CAPACITY (INCH)": "5", "BLADE CAPACITY (MM)": "125"}),
    ("COS/14/2400/GRZ", {"POWER (WATT)": "2400", "BLADE DIAMETER (MM)": "355"}),
    ("IMD/13/710/GRZ", {"POWER (WATT)": "710 W"}),
    ("BIW/3-4/1000/20-8/L2/EU", {"BARE TOOL": "Yes", "LITHIUM-ION BATTERY": "2 pcs", "BATTERY CHARGER": "Yes"}),
])
def test_ordering_rows(orders, code, values):
    assert orders[code][0]["values"] == values


def _specs(orders, code):
    o, ch = orders[code]
    variants = next((t for t in ch.tables if t.name == "VARIANTS"), None)
    return pt._specs_for(code, pt._variant_of(o, variants), ch)


def test_variant_columns_follow_the_ordering_groups(orders):
    """The cordless impact wrenches: each ordering group takes the VARIANTS column of the same torque and drive."""
    specs, _ = _specs(orders, "BIW/3-4/1000/20-8/L1/EU")
    assert specs["DRIVE_SIZE"] == '3/4"'
    assert specs["MAX._TORQUE"] == "High 1000 Nm, Medium 750 Nm, Low 650 Nm"
    assert specs["NO_LOAD_SPEED"] == "High 0-1400 RPM, Medium 0-1000 RPM, Low 0-650 RPM"
    assert specs["CHARGER"] == "Input: 220-240V, 50-60Hz, 130W; Output: 20V=4.5A"
    specs, _ = _specs(orders, "BIW/1-2/400X/20-4/L2/EU")
    assert (specs["DRIVE_SIZE"], specs["MAX._BOLT_CAPACITY"], specs["NET_WEIGHT_(INCL._BATTERY)"]) == ('1/2"', "M22", "1.9 kg")


def test_per_model_columns_and_accessories(orders):
    specs, acc = _specs(orders, "RRH/26/800/GRZ")
    assert (specs["IMPACT_ENERGY"], specs["NO-LOAD_SPEED"], specs["DRILLING_CAPACITY_–_CONCRETE"]) == ("3.0 J", "0–1050 RPM", "26 mm")
    assert acc[:4] == ["Drill bit 6 × 140 MM (1 pc)", "Drill bit 8 × 140 MM (1 pc)", "Drill bit 10 × 140 MM (1 pc)",
                       "Chisel 14 × 240 MM (2 pcs)"]
    _, acc4 = _specs(orders, "MBC/4/1100/GRZ")
    _, acc5 = _specs(orders, "MBC/5/1300/GRZ")
    assert "Water pipe (1 pc)" in acc4 and not any("Water" in a for a in acc5)   # printed "—" for the 5" model


def test_named_column_tables(orders):
    specs, _ = _specs(orders, "COS/14/2400/GRZ")
    assert specs["CUTTING_CAPACITY_AT_45_DEGREE"] == "Round 110 mm, Square 90 mm x 90 mm, Rectangular 100 mm x 80 mm, Angle 90 mm x 90 mm"
    specs, _ = _specs(orders, "HGN/2000/GRZ")
    assert (specs["TEMPERATURE"], specs["AIR_FLOW"]) == ("Setting I 450º C, Setting II 600º C", "Setting I 300 LPM, Setting II 500 LPM")
    specs, _ = _specs(orders, "IMD/13/650/GRZ")      # a table beside the ACCESSORIES INCLUDED one
    assert (specs["RATED_VOLTAGE"], specs["NO-LOAD_SPEED"], specs["CHUCK_CAPACITY"]) == ("220-240V", "0–2,800 RPM", "1.5–13 mm")


def test_features_and_applications(chapters):
    ch = next(c for c in chapters if c.number == "05")
    assert ch.description.startswith("Designed for drilling applications, the GROZ Rotary Hammers")
    assert "Powerful Motor: Delivers consistent power for reliable, trouble-free operation" in ch.features
    assert any(f.startswith("Four Operating Modes: Rotary Drilling: For drilling in metal & wood; Hammer Drilling:")
               for f in ch.features)
    assert ch.applications[0] == "Drilling in concrete, brick, metal & wood"


@pytest.mark.parametrize("code, page, assoc, label", [
    ("ANG/4/680/B/GRZ", 9, "direct_product", "labelled ANG/4/680/B/GRZ"),
    ("ANG/4/750/B/GRZ", 9, "product_family", "labelled ANG/4/680/B/GRZ"),   # same grinder, another motor power
    ("ANG/7/2400/L/GRZ", 10, "direct_product", "labelled ANG/7/2400/L/GRZ"),
    ("BIW/1-2/400X/20-4/L1/EU", 5, "product_family", '"400 NM ( X-RANGE)" column'),
    ("BIW/3-4/1000/20-8/L1/EU", 5, "product_family", '"1000 NM" column'),
    ("DMH/7/GRZ", 19, "product_family", "model tag DMH-7"),                # the photo is on the next page
    ("DMH/27/GRZ", 24, "product_family", "on the chapter page"),           # not page 25's photo of a worker
    ("MBC/4/1100/GRZ", 12, "product_family", "largest cut-out photo"),
])
def test_pictures(pictures, code, page, assoc, label):
    pic = pictures[code]
    assert pic is not None
    p, a, evidence = pic
    assert (p["page"], a) == (page, assoc)
    assert label in evidence


def test_every_product_has_a_picture_and_variants_differ(pictures):
    assert all(pictures.values())
    biw = {code: pictures[code][0]["rect"] for code in pictures if code.startswith("BIW/")}
    assert len(set(biw.values())) == 4                       # one picture per torque / drive
    assert biw["BIW/1-2/600/20-4/L1/EU"] == biw["BIW/1-2/600/20-4/L2/EU"]


def test_categories_and_price_alias(site):
    """Cordless chapters are Cordless Tools, corded ones Corded Power Tools. The 400 Nm wrench, printed 400X in the
    catalogue and 400 in the price list, is shown once, from the catalogue, with the price list's MRP."""
    pt_products = [p for p in site["products"] if p["catalogue"]["pdf"] == PT_PDF]
    assert len(pt_products) == 32
    cats = {p["cat_nr"]: p["category"] for p in pt_products}
    assert cats["BID/13/20-2/L1/EU"] == "Cordless Tools" and cats["DMH/16/GRZ"] == "Corded Power Tools"
    codes = [p["cat_nr"] for p in site["products"]]
    assert "BIW/1-2/400/20-4/L1/EU" not in codes and codes.count("BIW/1-2/400X/20-4/L1/EU") == 1
    biw = next(p for p in pt_products if p["cat_nr"] == "BIW/1-2/400X/20-4/L1/EU")
    assert biw["price"]["mrp"] == 25998.0
    assert price_code("BIW/1-2/400X/20-4/L2/EU") == "BIW/1-2/400/20-4/L2/EU"
    assert next(p for p in pt_products if p["cat_nr"] == "BIW/1-2/600/20-4/L1/EU")["price"]["mrp"] == 33998.0
    assert all(p["image"] for p in pt_products)
    assert all(p["title_source"]["rule"] == "chapter title" for p in pt_products)
