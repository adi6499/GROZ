"""Fluid Handling CC-07 pictures for products the grid rule left without one (rules 3.4.0, grid_pictures.py).

Asked for by the owner on 30 Nov 2026. Every expected picture below was checked on the printed catalogue page
(Fluid_Handling_Catalogue_spread.pdf, PDF page numbers). A confirmed picture is never changed by these rules.
"""

import pymupdf
import pytest

from backend.extractor.grid_pictures import is_spare, names, size_of
from backend.extractor.image_extractor import ImageExtractor
from backend.extractor.product_builder import ProductBuilder

FH = "Fluid_Handling_Catalogue_spread.pdf"


@pytest.fixture(scope="module")
def doc():
    d = pymupdf.open(FH)
    yield d
    d.close()


@pytest.fixture(scope="module")
def page_products(tmp_path_factory, doc):
    """Process a page once per module; crops go to a temporary folder, never to output/."""
    builder = ProductBuilder(ImageExtractor(str(tmp_path_factory.mktemp("out") / "images")))
    cache = {}

    def get(n):
        if n not in cache:
            cache[n] = builder.process_page(doc[n - 1], FH, n)
        return cache[n]

    return get


def one(items, cat_nr):
    hits = [p for p in items if p.cat_nr == cat_nr]
    assert len(hits) == 1, f"{cat_nr}: {len(hits)}"
    return hits[0]


def picture(p):
    """(PDF page, rounded box) of a product's picture, or None (no picture or only an unconfirmed one)."""
    if not p.images or p.images[0].association_type == "unresolved":
        return None
    b = p.images[0].bounding_box
    return p.images[0].physical_page_number, (round(b.x0), round(b.y0), round(b.x1), round(b.y1))


def test_a_label_names_a_code_with_parts_left_out():
    assert names("BHC-10", "BHC/10/B") > 0          # printed beside the coupler, p64
    assert names("G5-CL", "G5RF/B-CL") > 0          # clear tube variant, p37
    assert names("G4PST-CL", "G4RF/PST/B-CL") > 0
    assert names("G5-CL", "BRL/G1-CL") == 0         # a barrel is not the gun
    assert names("3X", "G2R/B") == 0                # "3X ADVANTAGE" is no label
    assert names("G5-PRO", "G5R/B") == 0
    assert names("G5", "G5R/B") < names("G5-PRO", "G5R/PRO/B")  # the most specific label wins


def test_spare_parts_are_known_by_their_table():
    assert is_spare({"table_section": "SPARES"})
    assert is_spare({"description": "12\" (300 mm) replacement hose"})
    assert is_spare({"table_section": "SERVICE PARTS"})
    assert not is_spare({"table_section": "ONE LI-ION BATTERY", "description": "Battery powered grease gun"})


def test_another_size_is_a_number_ending_its_part():
    assert size_of("MP22/R") == ("MP#/R", 22) and size_of("MP23/R") == ("MP#/R", 23)
    assert size_of("OC/15/BS/R")[0] == "OC/#/BS/R"
    assert size_of("MP21B/F")[0] == size_of("MP23B/F")[0]              # brass pump cans, two digits each
    # G1R and G10R are two models: a single digit with letters after it has no size, so G1R meets no other code
    assert size_of("G1R/HD/B") is None


def test_variant_labels_beside_and_under_their_pictures(page_products):
    p35 = page_products(35)  # VARIANTS: G5, G4-PST, G5-PRO printed left of their pictures
    assert picture(one(p35, "G5R/B")) == (35, (140, 152, 225, 249))
    assert picture(one(p35, "G4R/PST/B")) == (35, (118, 260, 227, 349))
    clear = one(page_products(37), "G5RF/B-CL")  # "G5-CL" leaves out parts of the code: said so, not "begins with"
    assert "G5-CL" in clear.images[0].evidence and "leaves out parts of the code" in clear.images[0].evidence
    p64 = page_products(64)  # five couplers, each name printed in the block before its picture
    assert picture(one(p64, "BHC/10/B")) == (64, (212, 354, 262, 451))
    assert picture(one(p64, "HOC/1/B")) == (64, (205, 484, 264, 578))
    assert picture(one(p64, "PCN/1/B")) == (64, (465, 247, 527, 328))
    assert picture(one(p64, "PCN/3/B")) == (64, (462, 367, 522, 453))
    assert picture(one(p64, "PCN/2/B")) == (64, (457, 494, 529, 580))


def test_small_photos_over_their_codes_and_one_line_tables(page_products):
    p338 = page_products(338)  # blow gun accessories: a small photo over each one-line table
    assert picture(one(p338, "NZL/SIL/ABG/3")) == (338, (259, 670, 284, 738))
    assert picture(one(p338, "NZL/VEN/ABG/3")) == (338, (373, 665, 398, 738))
    assert "own one-line table" in one(p338, "PS/ABG/3").images[0].evidence


def test_battery_grease_guns_take_the_picture_after_the_page_turn(page_products):
    p56 = page_products(56)
    gun = one(p56, "BGG/20-4/L1/US")
    assert gun.images[0].physical_page_number == 55 and "under the tab BGG" in gun.images[0].evidence
    adaptor = one(p56, "ADP/RB/DMM/BGG")
    assert adaptor.images[0].association_type == "direct_product" and adaptor.images[0].physical_page_number == 55
    for spare in ("RB/BGG/20-4L1", "BC/BGG/20-4L1/US", "HOS/BG/40/N"):  # battery, charger, hose: no gun picture
        assert picture(one(p56, spare)) is None


def test_ambiguous_or_misleading_pictures_are_left_out(page_products):
    # p71: the spring guard hoses' caption is split between the hose photo and the "Incorrect / Correct" diagram
    assert picture(one(page_products(71), "GHC-12/SPR/B")) is None
    # p241: the only labelled sister of the 220 V AC pump is the 12 V DC pump
    assert picture(one(page_products(241), "DEFP/220A")) is None


def test_captions_and_shapes(page_products):
    p217 = page_products(217)  # truck drains: GRAVITY DRAIN / WITH MANUAL ROTARY PUMP headers
    assert "gravity drain" in one(p217, "TD/68G").images[0].evidence
    # p115: the Z swivels take the picture captioned "360° Z Swivel", not the straight swivel labelled HFC
    assert picture(one(page_products(115), "HFC/1-4F/1-4M/B")) == (115, (367, 597, 532, 755))
    p188 = page_products(188)  # spouts: FS and RS printed under their pictures; a paragraph is no caption
    assert picture(one(p188, "FS/5")) == (188, (266, 115, 414, 323))
    assert picture(one(p188, "RS/5")) == (188, (384, 125, 562, 331))
    p80 = page_products(80)  # grease fittings continued: the shape pictured on the family's first page (p78)
    straight = one(p80, "GFT/1-8/27")
    assert straight.images[0].physical_page_number == 78 and "straight" in straight.images[0].evidence
    p183 = page_products(183)  # oil cans: the same can in another size, pictured on p182
    can = one(p183, "MP21/R")
    assert can.images[0].physical_page_number == 182 and "same model in another size" in can.images[0].evidence
