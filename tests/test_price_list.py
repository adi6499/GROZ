"""The GROZ Industrial Price List 2026 (revised MRP, Aug 2026): its prices must be read exactly as printed, matched to
products only by the exact CAT NR., and shown without inventing anything (backend/extractor/price_list.py).

The price list PDF is not in git (a dealer copy, see .gitignore): the tests that read it are skipped without it."""

import os

import pymupdf
import pytest

from backend.extractor import price_list as pl
from backend.site.catalogue_export import (PL_PAGES, PL_PDF, PL_SECTIONS, price_list_repeats, write_prices)
from tools.build_product_pages import inr, price_html

needs_pdf = pytest.mark.skipif(not os.path.isfile(PL_PDF), reason=f"{PL_PDF} is not in this folder (it is not in git)")


@pytest.fixture(scope="module")
def rows():
    with pymupdf.open(PL_PDF) as doc:
        return pl.read_price_list(doc, PL_PAGES)


@pytest.fixture(scope="module")
def index(rows):
    return pl.price_index(rows)


@needs_pdf
def test_every_priced_row_is_read(rows):
    """Every product row has an 8-digit HSN code: there are as many rows as 8-digit numbers on the product pages."""
    import re
    with pymupdf.open(PL_PDF) as doc:
        printed = sum(len(re.findall(r"(?<!\d)\d{8}(?!\d)", doc[p - 1].get_text())) for p in PL_PAGES)
    assert len(rows) == printed == 390
    assert all(r.mrp > 0 and r.moq and r.hsn and r.gst for r in rows), "a row without MRP, MOQ, HSN or GST"


@needs_pdf
@pytest.mark.parametrize("code, mrp, moq, page, heading", [
    ("BV/F/75", 4421.00, 4, 12, "BEARING PULLERS"),
    ("GFT/KIT/M-80", 2798.00, 1, 23, "GREASE FITTING KITS"),           # printed "2,798 .00" (with a space)
    ("TMK/GP3H/A/BSP", 115356.00, 1, 25, "GREASE PUMP KITS WITH HD TROLLEY"),  # printed "1,15,356 .00"
    ("BGG/20-4/L1/EU", 33073.00, 1, 22, "BATTERY POWERED GREASE GUN"),
])
def test_printed_values(index, code, mrp, moq, page, heading):
    ok, _ = index
    r = ok[pl.code_key(code)]
    assert (r.mrp, r.moq, r.page, r.heading) == (mrp, moq, page, heading)


@needs_pdf
def test_one_price_per_code(rows, index):
    ok, conflicts = index
    assert conflicts == {}
    assert len(ok) == 389  # ZSA/HOS/FPM/12 is printed twice, at the same price
    assert sum(1 for r in rows if pl.code_key(r.cat_nr) == pl.code_key("ZSA/HOS/FPM/12")) == 2


def test_codes_match_only_exactly():
    assert pl.code_key(" bv/f/75 ") == pl.code_key("BV/F/75") == "BV/F/75"
    assert pl.code_key("BV/F/7") != pl.code_key("BV/F/75")
    assert pl.code_key("BV / F / 75") == "BV/F/75"  # spaces inside a printed code are not part of it


@needs_pdf
def test_every_section_has_a_category(rows):
    assert {r.section or r.chapter for r in rows} <= set(PL_SECTIONS)


@needs_pdf
def test_pictures_only_from_the_products_own_block(rows):
    """Spares and the two replacement filter cartridges print no picture of their own; every other row has the
    picture printed beside its block, with the page it is on."""
    without = sorted(r.cat_nr for r in rows if not r.picture and not r.spares_of)
    assert without == ["FF/FFS/10", "FF/FFS/10-WB"]
    assert not any(r.picture for r in rows if r.spares_of)
    for r in rows:
        if r.picture:
            assert f"page {r.picture['page']}" in r.picture["evidence"]
            assert r.picture["page"] in (r.page, r.page - 1)


def test_rupees_in_indian_grouping():
    assert inr(186) == "₹186"
    assert inr(17998) == "₹17,998"
    assert inr(115356) == "₹1,15,356"
    assert inr(1234567) == "₹12,34,567"
    assert inr(12.5) == "₹12.50"
    assert inr(None) == ""


def test_product_page_price_line():
    p = {"price": {"mrp": 4421.0, "moq": 4, "page": 12, "list": "GROZ Industrial Price List 2026", "market": "India"}}
    html = price_html(p)
    assert "MRP ₹4,421" in html and "minimum order 4" in html and "page 12" in html
    assert ">India</span>" in html  # sold in India: printed in the GROZ India price list
    assert ">India</span>" not in price_html({"price": {**p["price"], "market": None}})
    assert price_html({}) == ""


def test_price_list_repeats_are_left_out():
    """A product a catalogue prints is shown from the catalogue (with the price list's MRP), never twice."""
    cat = {"source_pdf": "Hand_Tool_Catalogue_low_res_with_cover.pdf", "cat_nr": "BV/F/75"}
    repeat = {"source_pdf": PL_PDF, "cat_nr": "bv/f/75"}
    new = {"source_pdf": PL_PDF, "cat_nr": "BID/13/20-2/L1/EU"}
    twice = {"source_pdf": PL_PDF, "cat_nr": "BID/13/20-2/L1/EU"}
    left_out = price_list_repeats([cat, repeat, new, twice])
    assert [id(r) for r in left_out] == [id(repeat), id(twice)]


def test_prices_file_has_only_printed_prices(tmp_path):
    data = {"meta": {"prices": {"list": "GROZ Industrial Price List 2026", "currency": "INR", "note": "MRP"}},
            "products": [{"id": "a", "price": {"mrp": 4421.0, "moq": 4}}, {"id": "b"}]}
    path = tmp_path / "prices.json"
    assert write_prices(data, str(path)) == 1
    import json
    out = json.loads(path.read_text(encoding="utf-8"))
    assert out["items"] == {"a": {"mrp": 4421.0, "moq": 4}}
    assert out["currency"] == "INR"


@needs_pdf
def test_no_invisible_characters_and_no_order_number_explained(tmp_path):
    """The PDF's fonts map some list markers to control characters (U+0007 on page 37): they are dropped. The price
    list prints no ORD NR., and every record says so instead of leaving the gap unexplained."""
    import re
    from backend.extractor.image_extractor import ImageExtractor
    with pymupdf.open(PL_PDF) as doc:
        rows = pl.read_price_list(doc, [37])
        assert all(not re.search(r"[\x00-\x08\x0b-\x1f]", r.row_text + r.description) for r in rows)
        assert any("2. Electric DEF Pump" in r.description for r in rows)
        recs = pl.records(doc, PL_PDF, ImageExtractor(str(tmp_path)), [37])
    assert recs and all(r.ord_nr is None and [n.field_name for n in r.editorial_notes] == ["ord_nr"] for r in recs)


@needs_pdf
def test_thin_pictures_are_kept(tmp_path):
    """The magnetic tool holders on page 9 are pictured as thin bars (94 x 12 pt and 180 x 10 pt)."""
    from backend.extractor.image_extractor import ImageExtractor
    with pymupdf.open(PL_PDF) as doc:
        recs = pl.records(doc, PL_PDF, ImageExtractor(str(tmp_path)), [9])
    pictured = {r.cat_nr: len(r.images) for r in recs if r.cat_nr.startswith("MTH/")}
    assert pictured and all(pictured.values()), pictured


@needs_pdf
def test_blocks_that_run_on_keep_their_own_picture_and_heading(rows):
    """A block that runs on to the next page keeps the picture printed beside it (the tote kits on p38 are not
    given the drum kits' picture, the 1" sockets on p14 not the deep sockets'); a group that opens a page after a
    heading's closed box takes nothing from that heading (the wheeled pumps on p26 are not rotary barrel pumps);
    the picture drawn on an inline panel is the one taken (the fuel meter on p35)."""
    by = {r.cat_nr: r for r in rows}
    for code in ("KIT/IBC/DEF/4/EU/D", "KIT/IBC/DEF/5/EU/D"):
        assert by[code].picture["page"] == 37
        assert by[code].picture["rect"] == by["KIT/IBC/DEF/1/EU"].picture["rect"]
    assert by["KIT/DRM/DEF/1/EU"].picture["page"] == 38
    assert by["ISKT/H/0-1/65"].picture["rect"] == by["ISKT/H/0-1/19"].picture["rect"]
    for code in ("V12W", "V16W", "V30W"):
        assert (by[code].heading, by[code].group, by[code].features) == (None, "WITH WHEELS", [])
    assert by["V25/3R/SPL/F"].heading == "ROTARY BARREL PUMP"
    assert by["FM/OV-10/BSP"].picture["xref"] != 0


def test_a_run_on_block_keeps_the_page_its_heading_is_printed_on(rows):
    """TOTE TRANSFER KITS is printed on page 37; two of its kits are on page 38 (rules 4.0.3)."""
    kits = {r.cat_nr: r for r in rows if r.cat_nr.startswith("KIT/IBC/DEF/")}
    assert kits["KIT/IBC/DEF/4/EU/D"].page == 38 and pl.title_of(kits["KIT/IBC/DEF/4/EU/D"])[0] == "TOTE TRANSFER KITS"
    assert pl.title_page(kits["KIT/IBC/DEF/4/EU/D"]) == pl.title_page(kits["KIT/IBC/DEF/5/EU/D"]) == 37
    assert pl.title_page(kits["KIT/IBC/DEF/1/EU"]) == kits["KIT/IBC/DEF/1/EU"].page == 37
    assert all(pl.title_page(r) == r.page for r in rows if not r.continued)
