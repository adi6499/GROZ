"""Build site/data/catalogue.json for the catalogue website from output_v2 (read-only).

  .venv/Scripts/python.exe build_site_data.py
  .venv/Scripts/python.exe build_site_data.py --preview   # local preview of batches awaiting approval (not deployed)

Also writes review/display_titles.csv: every product whose display title (read from the catalogue
PDF) differs from its extracted heading, with the evidence. Re-run after output_v2 or
review/preview_*.csv change. See backend/site/catalogue_export.py and backend/site/titles.py.
"""

import sys

from backend.site.catalogue_export import (PREVIEW_DATASETS, PREVIEW_PRICE_LISTS, PREVIEW_SITE_DATA, PRICE_LISTS, PRICE_REPORT,
                                           PRICES, SITE_DATA, TITLE_REVIEW, build, write, write_price_report, write_prices,
                                           write_title_review)


def main() -> int:
    if "--preview" in sys.argv:
        # output_v2 plus the batches awaiting approval, into a file the site loads only with ?data=preview
        if not PREVIEW_DATASETS:
            print("No batch is awaiting approval, so there is no preview to build (see PREVIEW_DATASETS).")
            return 1
        data = build(extra=PREVIEW_DATASETS, price_lists=PREVIEW_PRICE_LISTS)
        write(data, PREVIEW_SITE_DATA)
        m = data["meta"]
        if PREVIEW_PRICE_LISTS:
            n = write_price_report(data, PREVIEW_PRICE_LISTS)
            print(f"Prices: {m['prices']['products_priced']} products priced from {m['prices']['rows']} price-list rows "
                  f"({m['price_list_repeats_left_out']} price-list products already in a catalogue); {PRICE_REPORT}: {n} rows")
        print(f"{PREVIEW_SITE_DATA}: {m['records']} products ({m['with_confirmed_image']} with a confirmed image); "
              f"{m['fuel_duplicates_left_out']} FUEL CAT 400 products also in CC-07 left out")
        print("Categories:", {c["name"]: c["records"] for c in data["categories"]})
        return 0
    data = build()
    write(data)
    n = write_title_review(data)
    m = data["meta"]
    priced = write_prices(data)
    print(f"{PRICES}: {priced} products with an MRP")
    if PRICE_LISTS:
        write_price_report(data, PRICE_LISTS)
    print(f"{SITE_DATA}: {m['records']} products ({m['with_confirmed_image']} with a confirmed image, "
          f"{m['verified']} verified, {m['fields_under_review']} fields withheld as under review; "
          f"{m['fuel_duplicates_left_out']} FUEL CAT 400 products also in CC-07 left out, "
          f"{m['workshop_repeats_left_out']} Workshop Tools CB-05 products shown once)")
    print(f"Display titles by rule: {m['titles_by_rule']}")
    print(f"{TITLE_REVIEW}: {n} products whose display title differs from the extracted heading "
          f"({m['heading_relations']})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
