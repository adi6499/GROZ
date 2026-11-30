"""Videos and field trials on the product pages (tools/build_product_pages.py, 30 Nov 2026).

The same rules as the catalogue page (site/assets/js/core.mjs proofEntry / proofFor; site/tests/core.test.mjs
uses the same examples): an entry shows only when it is complete (a video: title and a YouTube address or a
file in site/videos/; a trial or recommendation: what was said, who said it and where it came from), and only
on the products it names. With no entries, every product page is exactly as before.
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import build_product_pages as b  # noqa: E402


def product(cat_nr, title, category):
    return {"id": cat_nr.replace("/", "-"), "cat_nr": cat_nr, "ord_nr": "1", "title": title, "heading": None,
            "category": category, "brand": "GROZ", "catalogue": {"title": "CC-07", "pdf": "x.pdf", "href": "x.pdf"},
            "page": 1, "printed_page": "1", "dimensions_inch": None, "dimensions_mm": None, "box_qty": None,
            "specs": [], "under_review": [], "image": None, "status_label": "Not yet verified"}


GUN = product("BGG/20-4/L1/EU", "Battery Powered Grease Gun", "Battery Grease Guns")
OTHER = product("G2R/B", "Lever Grease Gun Dual Piston", "Greasing Equipment")
PROOF = {"items": [
    {"type": "video", "for": {"titles": ["battery powered  grease gun"]}, "title": "Loading a cartridge",
     "url": "https://youtu.be/dQw4w9WgXcQ", "kind": "Installation video"},
    {"type": "video", "for": {"category": "Battery Grease Guns"}, "title": "Kept with the site", "url": "videos/bgg.mp4"},
    {"type": "trial", "for": {"codes": ["BGG/20-4/L1/EU"]}, "text": "Ran a month without fault.", "by": "A. Buyer, Mine Co",
     "source": "Email of 3 Mar 2027"},
    {"type": "trial", "for": {"codes": ["BGG/20-4/L1/EU"]}, "text": "No source given", "by": "Someone"},
    {"type": "recommendation", "for": {"codes": ["G2R/B"]}, "text": "Anonymous", "source": "Unknown"},
    {"type": "video", "for": {"codes": ["BGG/20-4/L1/EU"]}, "title": "Not a video address", "url": "https://example.com/v.mp4"},
    {"type": "video", "for": {}, "title": "For nothing", "url": "https://youtu.be/dQw4w9WgXcQ"},
]}


def test_complete_entries_show_on_the_products_they_name():
    found = b.proof_for(GUN, PROOF)
    assert [(v["title"], v["kind"], v["youtube"]) for v in found["videos"]] == [
        ("Loading a cartridge", "Installation video", "dQw4w9WgXcQ"), ("Kept with the site", "Product video", None)]
    assert [t["by"] for t in found["trials"]] == ["A. Buyer, Mine Co"]
    assert b.proof_for(OTHER, PROOF) == {"videos": [], "trials": []}
    assert b.proof_for(GUN, None) == {"videos": [], "trials": []}


def test_page_sections_and_unchanged_pages_without_entries():
    page = b.product_page(GUN, PROOF)
    assert "<h2>Videos</h2>" in page and "youtube-nocookie.com/embed/dQw4w9WgXcQ" in page and 'src="../videos/bgg.mp4"' in page
    assert "<h2>Field trials &amp; recommendations</h2>" in page and "Source: Email of 3 Mar 2027" in page
    assert "No source given" not in page and "Not a video address" not in page
    assert b.product_page(OTHER, PROOF) == b.product_page(OTHER) == b.product_page(OTHER, {"items": []})


def test_the_real_proof_file_has_only_complete_entries():
    with open(os.path.join(ROOT, "site", "data", "proof.json"), encoding="utf-8") as f:
        proof = json.load(f)
    assert isinstance(proof["items"], list)
    for i, item in enumerate(proof["items"], 1):
        assert b.proof_entry(item), f"proof.json item {i} is incomplete and would not show"
