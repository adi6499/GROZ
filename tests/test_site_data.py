"""The website's data export must be a faithful, read-only view of the extraction dataset."""

import csv
import hashlib
import json
import os
import re

import pymupdf
import pytest

from backend.site.catalogue_export import (CATALOGUES, DATASET, HIDDEN_SPECS, LEFT_OUT, PL_PDF, PL_SECTIONS, SITE_DATA, TITLE_REVIEW,
                                           build, category_for, display_methods, export_record, fuel_duplicates,
                                           price_list_repeats, workshop_repeats, heading_text, load_pending_corrections,
                                           title_review_rows)
from backend.site.titles import relation


@pytest.fixture(scope="module")
def dataset():
    with open(DATASET, encoding="utf-8") as f:
        return json.load(f)


@pytest.fixture(scope="module")
def source(dataset):
    """The dataset records the site shows: every one, except the Fuel CAT 400 products that CC-07 also
    prints (same order number), which are shown once, from CC-07, the catalogues left out of the site
    (Estwing, replaced by GROZ's own hammers on 24 Nov 2026), Workshop Tools CB-05 products printed again, and
    price-list rows whose CAT NR a catalogue prints (14 Dec 2026: the catalogue's product carries their MRP)."""
    shown = [r for r in dataset if r["source_pdf"] not in LEFT_OUT]
    dups = {id(r) for r in fuel_duplicates(shown)}
    shown = [r for r in shown if id(r) not in dups]
    repeats = {id(r) for r in workshop_repeats(shown)}  # Workshop Tools CB-05 products shown once
    shown = [r for r in shown if id(r) not in repeats]
    pl_repeats = {id(r) for r in price_list_repeats(shown)}  # price-list rows a catalogue already prints
    return [r for r in shown if id(r) not in pl_repeats]


@pytest.fixture(scope="module")
def site(source):
    with open(DATASET, "rb") as f:
        before = hashlib.sha256(f.read()).hexdigest()
    data = build()
    with open(DATASET, "rb") as f:
        assert hashlib.sha256(f.read()).hexdigest() == before, "building site data must not modify the dataset"
    return data


def test_only_estwing_and_fuel_cat_400_duplicates_of_cc07_products_are_left_out(dataset, source, site):
    estwing = [r for r in dataset if r["source_pdf"] == "Estwing_Hammer_E-03_Interactive_1.pdf"]
    assert set(LEFT_OUT) == {"Estwing_Hammer_E-03_Interactive_1.pdf"} and len(estwing) == 131  # kept in the dataset, not shown
    assert site["meta"]["catalogues_left_out"]["Estwing_Hammer_E-03_Interactive_1.pdf"]["records"] == 131
    assert not any(p["catalogue"]["pdf"] in LEFT_OUT for p in site["products"])
    assert not any(c["pdf"] in LEFT_OUT for c in site["catalogues"])
    left_out = fuel_duplicates(dataset)
    repeats = site["meta"]["workshop_repeats_left_out"]
    pl_repeats = site["meta"]["price_list_repeats_left_out"]
    # GROZ Industrial Price List 2026 rows a catalogue already prints (one printed twice): 315, + 8 cordless tools
    # since the Power Tools catalogue (18 Dec 2026)
    assert pl_repeats == 323
    assert (len(dataset) - len(estwing) - len(source) - repeats - pl_repeats == len(left_out)
            == site["meta"]["fuel_duplicates_left_out"] == 73)
    cc07 = [r for r in dataset if r["source_pdf"] == "Fluid_Handling_Catalogue_spread.pdf"]
    ords, cats = {r["ord_nr"] for r in cc07 if r["ord_nr"]}, {r["cat_nr"] for r in cc07 if r["cat_nr"]}
    assert all(r["source_pdf"] == "FUEL.pdf" and (r["ord_nr"] in ords if r["ord_nr"] else r["cat_nr"] in cats) for r in left_out)


def test_every_record_exported_once_with_its_own_identifiers(source, site):
    products = site["products"]
    assert len(products) == len(source) == site["meta"]["records"]
    assert len({p["id"] for p in products}) == len(products)
    for r, p in zip(source, products):
        assert (p["cat_nr"], p["ord_nr"], p["page"], p["catalogue"]["pdf"]) == (
            r["cat_nr"], r["ord_nr"], r["physical_page_number"], r["source_pdf"])
        assert (p["dimensions_inch"], p["dimensions_mm"], p["box_qty"]) == (r["dimensions_inch"], r["dimensions_mm"], r["box_qty"])


def test_no_specification_is_invented(source, site):
    for r, p in zip(source, site["products"]):
        shown = {s["key"]: s["value"] for s in p["specs"]}
        withheld = {u["key"] for u in p["under_review"]}
        assert set(shown) | withheld == {k for k, v in r["specifications"].items()
                                         if v not in (None, "") and k not in HIDDEN_SPECS}
        for key, value in shown.items():
            assert value == str(r["specifications"][key])


def test_verification_status_and_review_notes_pass_through(source, site):
    """The dataset's status and notes are shown as they are, except where a person's current decision
    in review/verifications.json says verified or flagged (see tests/test_verification.py)."""
    from backend.review import verification
    ledger = verification.load_ledger()
    for r, p in zip(source, site["products"]):
        state, _ = verification.state_for(ledger, p["id"], r)
        expected = {"verified": "verified", "flagged": "needs_review"}.get(state, r["verification_status"])
        assert p["status"] == expected
        assert len(p["notes"]) == len(r["editorial_notes"]) + (state == "flagged")
    assert site["meta"]["verified"] == sum(1 for p in site["products"] if p["status"] == "verified")


def test_only_supported_image_associations_are_shown(source, site):
    for r, p in zip(source, site["products"]):
        allowed = [im for im in r["images"] if im["association_type"] in ("direct_product", "product_family")]
        if not allowed:
            assert p["image"] is None
            assert p["image_candidate_unconfirmed"] == any(im["association_type"] == "unresolved" for im in r["images"])
        else:
            assert p["image"]["evidence"] == allowed[0]["association_type"]
            # the clear WebP copies (tools/build_display_images.py) of exactly that dataset picture
            stem = os.path.splitext(os.path.basename(allowed[0]["file_path"]))[0]
            assert (p["image"]["src"], p["image"]["thumb"]) == (f"img/full/{stem}.webp", f"img/thumb/{stem}.webp")
            for rel in (p["image"]["src"], p["image"]["thumb"]):
                assert os.path.isfile(os.path.join("site", rel))
            # an AI-enlarged picture says so (tools/build_display_images.py --ai writes the manifest)
            assert (p["image"].get("enlarged") == "ai") == (display_methods().get(stem) == "ai")


def test_values_awaiting_a_pending_correction_are_withheld(source, tmp_path):
    """A field listed as changed in a not-yet-applied preview is shown as 'under review', never with
    its old value; formatting-only differences (° vs ˚) are not withheld."""
    r = next(r for r in source if r["cat_nr"] == "LED/621")
    other = next(r for r in source if r["cat_nr"] == "LED/680")
    preview = tmp_path / "preview_batch_x.csv"
    with open(preview, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["change", "source_pdf", "page", "cat_nr", "field", "legacy_value", "new_value"])
        w.writeheader()
        w.writerow({"change": "spec changed", "source_pdf": r["source_pdf"], "page": r["physical_page_number"], "cat_nr": "LED/621",
                    "field": "specifications.beam_angle", "legacy_value": "270°", "new_value": "60˚"})
        w.writerow({"change": "spec changed", "source_pdf": other["source_pdf"], "page": other["physical_page_number"], "cat_nr": "LED/680",
                    "field": "specifications.beam_angle", "legacy_value": "120°", "new_value": "120˚"})
    pending = load_pending_corrections(str(tmp_path / "preview_*.csv"))
    assert len(pending) == 1
    p = export_record(r, pending)
    assert "beam_angle" in {u["key"] for u in p["under_review"]} and "beam_angle" not in {s["key"] for s in p["specs"]}
    assert "beam_angle" in {s["key"] for s in export_record(other, pending)["specs"]}


def test_rules_2_2_applied_nothing_is_withheld(dataset, site):
    """Decisions A-F were approved and applied (rules 2.2.0): no correction is pending, and the
    corrected readings are shown (review/applied/2026-10-14_rules-2.2.0)."""
    assert not load_pending_corrections()
    assert site["meta"]["fields_under_review"] == 0
    by_cat = {p["cat_nr"]: p for p in site["products"]}
    specs = lambda c: {s["key"]: s["value"] for s in by_cat[c]["specs"]}
    assert specs("LED/621").get("beam_angle") == "60˚"           # E: from the spec strip, not the "270°" callout
    assert specs("LED/800/EU").get("diameter") == '12-1/64" (305 mm)'  # A
    assert by_cat["LED/800/EU"]["dimensions_mm"] is None
    assert heading_text(next(r for r in dataset if r["cat_nr"] == "ECH-212X")) == "CLUB HAMMERS"  # F (Estwing: dataset only)
    assert specs("G/10/M1").get("table_caption") == "TAPER SHANK ARBORS - DIN 238"


def test_categories_follow_the_source_catalogue(source, site):
    """One category per catalogue, except CC-07 and Workshop Tools CB-05: the section (chapter) of its
    contents a product's printed page is in (and Battery Grease Guns for grease guns whose printed title
    names a battery)."""
    for r, p in zip(source, site["products"]):
        assert p["category"] == category_for(r, p["title"])
        if r["source_pdf"] == PL_PDF:  # the price list: the section (chapter) the row is printed in
            assert p["category"] in set(PL_SECTIONS.values()) | {"Battery Grease Guns"}, (p["cat_nr"], p["category"])
        elif r["source_pdf"] == "GROZ_Power_Tools_2026.pdf":  # its cordless and corded sections
            assert p["category"] in {"Cordless Tools", "Corded Power Tools"}, (p["cat_nr"], p["category"])
        elif r["source_pdf"] not in ("Fluid_Handling_Catalogue_spread.pdf", "Hand_Tool_Catalogue_low_res_with_cover.pdf"):
            assert p["category"] == CATALOGUES[r["source_pdf"]]["category"]
    assert sum(c["records"] for c in site["categories"]) == len(source)


def test_committed_site_data_matches_the_dataset(site):
    """Guards against a stale site/data/catalogue.json: rebuild with `python build_site_data.py`."""
    with open(SITE_DATA, encoding="utf-8") as f:
        committed = json.load(f)
    assert committed["meta"]["dataset_sha256"] == site["meta"]["dataset_sha256"]
    assert committed["products"] == site["products"]


def test_committed_title_review_matches(site):
    with open(TITLE_REVIEW, encoding="utf-8-sig", newline="") as f:
        committed = list(csv.DictReader(f))
    expected = [{k: str(v) for k, v in row.items()} for row in title_review_rows(site)]
    assert committed == expected


# ---------------------------------------------------------------- display titles (read from the PDFs)

# Checked against the rendered catalogue pages (see review/editorial_decisions.json, decision F).
PRINTED_TITLES = [
    # Workshop Tools CB-05 (rules 3.2.0): the title over the table, or on the facing left-hand page.
    ("Hand_Tool_Catalogue_low_res_with_cover.pdf", "CHID/2.5/12", "Club Hammers Indestructible Handle", "above"),
    ("Hand_Tool_Catalogue_low_res_with_cover.pdf", "SHID/6/16", "Sledge Hammer Indestructible Handle", "above"),
    ("Hand_Tool_Catalogue_low_res_with_cover.pdf", "SHID/SF/6/30", "Sledge Hammer Indestructible Handle", "facing"),
    ("Hand_Tool_Catalogue_low_res_with_cover.pdf", "AXE/HW/1.25/14", "Axes Hickory Wood Handle", "above"),
    ("Hand_Tool_Catalogue_low_res_with_cover.pdf", "MLTR/16B/FG", "Rubber Mallets", "above"),
    ("Precision_Catalogue_CA_03.pdf", "VB/C/2", "Vee Blocks Cast Iron", "above"),
    ("Precision_Catalogue_CA_03.pdf", "PAB/01/A", "Adjustable Angle Block 0-60°", "above"),
    ("Precision_Catalogue_CA_03.pdf", "SS/A/2", "Engineer’s Precision Squares", "facing"),
    ("Precision_Catalogue_CA_03.pdf", "COB/0-1", "Tool Bits & Cut Off Blades", "facing"),
    ("Precision_Catalogue_CA_03.pdf", "TB/0-1", "Tool Bits & Cut Off Blades", "above"),
    ("GROZ_LIGHTING_GL-10_1.pdf", "LED/550", "Worklight Impact Resistant", "above"),
    ("GROZ_LIGHTING_GL-10_1.pdf", "LED/621", "Worklight 270° Swivelling with Magnetic Base", "above"),
    ("GROZ_LIGHTING_GL-10_1.pdf", "LED/685T", "Cordless Sitelamp 3 Head Design", "spread"),
    ("tools_storage.pdf", "RTC/27-10/3/GRZ", '27" Rolling Tool Cabinets S10 Series', "spread"),
]


@pytest.mark.parametrize("pdf,cat_nr,title,rule", PRINTED_TITLES)
def test_display_title_is_the_title_printed_for_the_product(site, pdf, cat_nr, title, rule):
    p = next(p for p in site["products"] if p["catalogue"]["pdf"] == pdf and p["cat_nr"] == cat_nr)
    assert (p["title"], p["title_source"]["rule"]) == (title, rule)


def test_every_display_title_is_printed_on_its_cited_page(site):
    words = lambda s: re.findall(r"[0-9a-z]+", s.lower().replace("’", "'"))
    pages = {}
    for p in site["products"]:
        if not p["title"]:  # CC-07: two families start on the same page; CB-05: no title printed over the table
            assert p["title_source"] is None and p["catalogue"]["pdf"] in ("Fluid_Handling_Catalogue_spread.pdf",
                                                                           "Hand_Tool_Catalogue_low_res_with_cover.pdf")
            continue
        assert p["title_source"]["rule"] in {"above", "page", "spread", "facing", "contents", "price list heading",
                                             "chapter title"}
        key = (p["catalogue"]["pdf"], p["title_source"]["pdf_page"])
        if key not in pages:
            with pymupdf.open(key[0]) as doc:
                pages[key] = " ".join(words(doc[key[1] - 1].get_text()))
        assert " ".join(words(p["title"])) in pages[key], (p["cat_nr"], p["title"], key)
        if p["title_source"]["rule"] == "contents":  # the family the contents page lists for this printed page
            assert f"contents on PDF page {key[1]}" in p["title_source"]["evidence"]
            continue
        assert f"PDF page {key[1]}" in p["title_source"]["evidence"]
        if p["title_source"]["rule"] == "price list heading" and key[1] != p["page"]:
            # a price-list block that runs on to the next page: its heading is printed on the page before the row
            assert key[1] == p["page"] - 1 and f"row is (PDF page {p['page']})" in p["title_source"]["evidence"]
        elif p["title_source"]["rule"] == "chapter title" and key[1] != p["page"]:
            assert key[1] == p["page"] - 1   # Power Tools: the ordering table is on the page after the chapter page
        elif p["title_source"]["rule"] != "facing":
            assert key[1] == p["page"]


def test_extracted_heading_is_kept_alongside_the_title(source, site):
    for r, p in zip(source, site["products"]):
        assert p["heading"] == heading_text(r)
        assert p["heading_relation"] == relation(r.get("sub_title"), p["title"])


@pytest.mark.parametrize("extracted,printed,expected", [
    ("Tweezers", "Tweezers", "same"),
    ("Machinist’s Squares Excellent range of general purpose", "Machinist's Squares", "cleaned"),
    ("Floodlight", "Floodlight 12W", "expanded"),
    ("BS 876 SLEDGE HAMMERS •", "CLUB HAMMERS", "different"),
    ("SLEDGE HAMMERS - SOFT FACE", "SLEDGE HAMMERS - BRASS", "different"),
    (None, "Tool Bits & Cut Off Blades", "added"),
    ("Anything", None, "none"),
])
def test_heading_relation(extracted, printed, expected):
    assert relation(extracted, printed) == expected
