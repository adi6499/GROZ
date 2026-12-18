// Pure catalogue logic for the GROZ website: search, filters, sorting, comparison and quotation.
// No DOM access here, so every function can be unit-tested with `node --test "site/tests/*.test.mjs"`.
// Values are only ever read from product records; missing values are reported as missing.

export const PAGE_SIZE = 36;
export const MAX_COMPARE = 4;
export const MAX_QTY = 99999;
/** Where a quotation request is emailed (site/quote.php, on the groz.tools server). */
export const QUOTE_TO = "cart@groz.tools";
/** The currencies a visitor can ask prices in ("" = no preference). site/quote.php has the same list. */
export const CURRENCIES = [["USD", "US dollars (USD)"], ["EUR", "Euros (EUR)"], ["INR", "Indian rupees (INR)"], ["", "No preference"]];
const currencyName = (c) => (c ? (CURRENCIES.find(([k]) => k === c) || [])[1] : "") || ""; // "No preference": not shown
export const FACET_MAX_VALUES = 14;

// Which specifications summarise a product best on its card, per category. A description printed
// in the product's own table row comes first: it is what tells close variants apart.
const CARD_PRIORITY = {
  "LED Worklights": ["table_description", "lumens", "beam_distance", "run_time", "ip_rating", "battery"],
  "Tool Storage": ["table_description", "overall_load_capacity", "no_of_drawers", "top_options", "colour", "series"],
  "Striking Tools": ["head_weight", "weight", "overall_length", "length", "handle_length"],
  "Precision Tools": ["variant_label", "table_caption"],
};

export const STATUS_ORDER = ["verified", "unverified", "needs_review"];

// GROZ's own top-level categories, in the order of the main menu on groz-tools.com (India site,
// checked 17 Oct 2026), with the catalogue categories of this site that GROZ files under each:
// rolling tool cabinets and tool boxes under Mechanic's Tools, worklights under Lighting, hammers
// under Hand Tools. GROZ's menu has no place for precision measuring tools (its site search finds no
// micrometers, calipers, scribers or verniers), so Precision Tools follows GROZ's eight as a group of
// its own. A group with no categories here is not in this preview yet; `range` is what GROZ lists
// under it.
export const GROUPS = [
  // The data categories are the sections of GROZ's Fluid Handling CC-07 and Fuel CAT 400 catalogues.
  { name: "Lubrication", art: "grease", categories: ["Greasing Equipment", "Oiling Equipment", "Hose Reels", "Waste Oil Handling", "Drum Handling"], range: "Grease, oil and waste-oil handling, drum handling & hose reels" },
  { name: "Fuel & DEF", art: "fuel", categories: ["Fuel & DEF Handling"], range: "Fuel and DEF pumps, meters, nozzles & specialty pumps" },
  { name: "Air Tools", art: "air", categories: ["Air Handling", "Impact & Ratchet Wrenches"], range: "Impact wrenches & ratchets, blow guns & air control units" },
  { name: "Lighting", art: "light", categories: ["LED Worklights"] },
  // Workshop Tools CB-05 chapters (27 Nov 2026), filed where groz-tools.com files them.
  { name: "Hand Tools", art: "sledge", categories: ["Striking Tools", "Hacksaw Frames & Blades", "Vices & Clamps", "Woodworking Tools",
    "Spanners & Wrenches", "Pliers & Cutters", "Measuring & Marking", "Taps, Dies & Holders", "Specialty Hand Tools"] },
  { name: "Mechanic's Tools", art: "storage", categories: ["Tool Storage", "Sockets & Accessories", "Torque Tools", "Automotive Tools & Accessories"] },
  // + Corded Power Tools: the corded chapters of the Power Tools catalogue (18 Dec 2026).
  { name: "Power Tools", art: "drill", categories: ["Cordless Tools", "Corded Power Tools", "Battery Grease Guns"], range: "Cordless and corded power tools & battery grease guns" },
  { name: "New & Exciting", art: "spark", categories: [], range: "GROZ's newest products" },
  { name: "Precision Tools", art: "measure", categories: ["Precision Tools"] },
];

/** The group a catalogue category belongs to, or null. */
export function groupOf(category) {
  return GROUPS.find((g) => g.categories.includes(category)) || null;
}

/** The groups to show, with the categories this site has and their product counts. A group none of
 *  whose categories is in the data is `soon`. A data category that no group lists becomes a group
 *  of its own, so no product ever drops out of the navigation. */
export function siteGroups(categories) {
  const byName = new Map(categories.map((c) => [c.name, c]));
  const groups = GROUPS.map((g) => {
    const cats = g.categories.filter((name) => byName.has(name));
    return {
      name: g.name, art: g.art, categories: cats, soon: !cats.length,
      records: cats.reduce((n, name) => n + (byName.get(name).records || 0), 0),
      blurb: cats.length ? cats.map((name) => byName.get(name).blurb).filter(Boolean).join(" · ") : g.range,
    };
  });
  for (const c of categories) {
    if (!groupOf(c.name)) groups.push({ name: c.name, art: c.art, categories: [c.name], soon: false, records: c.records || 0, blurb: c.blurb || "" });
  }
  return groups;
}

export function norm(s) {
  return String(s ?? "").toLowerCase().normalize("NFKD").replace(/[̀-ͯ]/g, "");
}

/** Letters and digits only, upper case: "led 550", "LED-550" and "LED/550" share the key "LED550". */
export function codeKey(s) {
  return String(s ?? "").toUpperCase().replace(/[^A-Z0-9]/g, "");
}

// One shared collator: String.localeCompare with options builds a new collator on every call,
// which made sorting all 941 products take 60-90 ms.
const COLLATOR = new Intl.Collator("en", { numeric: true, sensitivity: "base" });

export function naturalCompare(a, b) {
  return COLLATOR.compare(String(a ?? ""), String(b ?? ""));
}

/** The product's printed title (read from the catalogue page), else its extracted heading. */
export function displayTitle(p) {
  return p.title || p.heading || null;
}

/** How a product's picture should be labelled: never presents an unconfirmed image as the product. */
export function imageState(p) {
  if (p.image) return p.image.evidence === "product_family"
    ? { kind: "family", label: "Family image" } : { kind: "direct", label: "Catalogue image" };
  if (p.image_candidate_unconfirmed) return { kind: "unconfirmed", label: "Image not confirmed" };
  return { kind: "none", label: "Image unavailable" };
}

export function searchText(p) {
  return [
    p.cat_nr, p.ord_nr, p.model_code, p.title, p.heading, p.category, groupOf(p.category)?.name, p.brand, p.catalogue?.title,
    p.dimensions_inch, p.dimensions_mm,
    ...(p.specs || []).flatMap((s) => [s.label, s.value]),
    p.price?.market === "India" ? "India" : null, // searching "india" finds the products sold in India
  ].filter((x) => x != null && x !== "").join(" ");
}

/** One product's search entry: its words, and its codes without punctuation. */
export function indexEntry(p) {
  return {
    hay: norm(searchText(p)),
    codes: [p.cat_nr, p.ord_nr, p.model_code].map(codeKey).filter(Boolean),
  };
}

export function buildIndex(products) {
  const index = new Map();
  for (const p of products) index.set(p.id, indexEntry(p));
  return index;
}

/** Every word of the query must match (text or product code); a whole-query code also matches. */
export function matchesQuery(entry, query) {
  const tokens = norm(query).split(/\s+/).filter(Boolean);
  if (!tokens.length) return true;
  if (!entry) return false;
  const whole = codeKey(query);
  if (whole.length >= 3 && entry.codes.some((c) => c.includes(whole))) return true;
  return tokens.every((t) => {
    if (entry.hay.includes(t)) return true;
    const k = codeKey(t);
    return k.length >= 2 && entry.codes.some((c) => c.includes(k));
  });
}

export function emptyFilters() {
  return { query: "", categories: new Set(), facets: new Map(), withImage: false, statuses: new Set(), withNotes: false, inIndia: false };
}

export function filterProducts(products, index, f) {
  return products.filter((p) =>
    (!f.categories.size || f.categories.has(p.category)) &&
    (!f.withImage || !!p.image) &&
    (!f.inIndia || soldInIndia(p)) &&
    (!f.statuses.size || f.statuses.has(p.status)) &&
    (!f.withNotes || (p.notes || []).length > 0) &&
    [...f.facets].every(([key, values]) => !values.size || (p.specs || []).some((s) => s.key === key && values.has(s.value))) &&
    matchesQuery(index.get(p.id), f.query));
}

export function activeFilterCount(f) {
  let n = f.categories.size + f.statuses.size + (f.withImage ? 1 : 0) + (f.withNotes ? 1 : 0) + (f.inIndia ? 1 : 0) + (f.query.trim() ? 1 : 0);
  for (const values of f.facets.values()) n += values.size;
  return n;
}

/** Specification filters that make sense for the given products: 2-14 distinct values, used by 3+ products;
 *  those printed for the most products first. */
export function facetGroups(products) {
  const groups = new Map();
  for (const p of products) {
    for (const s of p.specs || []) {
      if (!groups.has(s.key)) groups.set(s.key, { key: s.key, label: s.label, counts: new Map() });
      const g = groups.get(s.key);
      g.counts.set(s.value, (g.counts.get(s.value) || 0) + 1);
    }
  }
  return [...groups.values()]
    .filter((g) => g.counts.size >= 2 && g.counts.size <= FACET_MAX_VALUES && [...g.counts.values()].reduce((a, b) => a + b, 0) >= 3)
    .map((g) => ({
      key: g.key,
      label: g.label,
      products: [...g.counts.values()].reduce((a, b) => a + b, 0),
      values: [...g.counts].map(([value, count]) => ({ value, count })).sort((a, b) => naturalCompare(a.value, b.value)),
    }))
    .sort((a, b) => b.products - a.products);
}

/* Prices (14 Dec 2026): the MRP printed in the GROZ Industrial Price List 2026, in Indian rupees, inclusive of all
   taxes. A product has `price` only when the price list prints its CAT NR. (backend/site/catalogue_export.py). */
export const PRICE_NOTE = "MRP in Indian rupees, inclusive of all taxes, from the GROZ Industrial Price List 2026 (revised August 2026). "
  + "Prices are subject to change; those ruling on the date of dispatch apply.";
const INR = new Intl.NumberFormat("en-IN", { maximumFractionDigits: 2 });

/** "₹17,998" or "₹1,15,356" (Indian digit grouping); paise only when printed (₹12.50). "" without a price. */
export function inr(n) {
  if (typeof n !== "number" || !Number.isFinite(n)) return "";
  return "₹" + (Number.isInteger(n) ? INR.format(n) : new Intl.NumberFormat("en-IN", { minimumFractionDigits: 2, maximumFractionDigits: 2 }).format(n));
}

/** Printed in the GROZ India price list ("for circulation in India and SAARC nations"): the site tags it "India". */
export function soldInIndia(p) {
  return p?.price?.market === "India";
}

/** The product's MRP as text, or "" when the price list does not print it. */
export function mrpText(p) {
  return p?.price ? inr(p.price.mrp) : "";
}

export function sortProducts(list, mode) {
  const a = [...list];
  if (mode === "price-asc" || mode === "price-desc") {
    // products without a price keep their catalogue order, after the priced ones
    const dir = mode === "price-asc" ? 1 : -1;
    return a.map((p, i) => [p, i]).sort(([x, i], [y, j]) => (x.price ? 0 : 1) - (y.price ? 0 : 1)
      || (x.price && y.price ? dir * (x.price.mrp - y.price.mrp) : 0) || i - j).map(([p]) => p);
  }
  if (mode === "code") a.sort((x, y) => naturalCompare(x.cat_nr, y.cat_nr));
  else if (mode === "ord") a.sort((x, y) => (x.ord_nr ? 0 : 1) - (y.ord_nr ? 0 : 1) || naturalCompare(x.ord_nr, y.ord_nr));
  else if (mode === "page") a.sort((x, y) => naturalCompare(x.catalogue?.title, y.catalogue?.title) || x.page - y.page);
  else if (mode === "title") a.sort((x, y) => (displayTitle(x) ? 0 : 1) - (displayTitle(y) ? 0 : 1)
    || naturalCompare(displayTitle(x), displayTitle(y)) || naturalCompare(x.cat_nr, y.cat_nr));
  return a; // "catalogue": the order of the source catalogues
}

/** Position of a product in a result list, for previous/next navigation in the detail view. */
export function neighbours(list, id) {
  const i = list.findIndex((p) => p.id === id);
  if (i < 0) return { index: -1, total: list.length, prev: null, next: null };
  return { index: i, total: list.length, prev: list[i - 1]?.id ?? null, next: list[i + 1]?.id ?? null };
}

/** Up to n label/value pairs for a product card; only values present in the record. */
export function summarySpecs(p, n = 2) {
  const out = [];
  const push = (label, value) => { if (value != null && value !== "" && out.length < n && !out.some((o) => o.label === label)) out.push({ label, value: String(value) }); };
  for (const key of CARD_PRIORITY[p.category] || []) {
    const s = (p.specs || []).find((x) => x.key === key);
    if (s) push(s.label, s.value);
  }
  if (p.dimensions_mm) push("Size (mm)", p.dimensions_mm);
  else if (p.dimensions_inch) push("Size (inch)", p.dimensions_inch);
  if (p.box_qty != null) push("Box quantity", p.box_qty);
  for (const s of p.specs || []) push(s.label, s.value);
  return out;
}

function cell(v) {
  return v == null || v === "" ? { state: "missing", text: "Not specified" } : { state: "value", text: String(v) };
}

/** Rows for the detail view: core fields always shown (missing ones say so), then the record's specs. */
export function detailRows(p) {
  const rows = [
    ["CAT NR (catalogue number)", p.cat_nr],
    ["ORD NR (order number)", p.ord_nr],
    ["Size (inch)", p.dimensions_inch],
    ["Size (mm)", p.dimensions_mm],
    ["Box quantity", p.box_qty == null ? null : String(p.box_qty)],
    ...(p.price ? [["MRP (₹, incl. all taxes)", inr(p.price.mrp)], ["Minimum order quantity", p.price.moq == null ? null : String(p.price.moq)],
      ["HSN code", p.price.hsn]] : []),
    ...(p.specs || []).map((s) => [s.label, s.value]),
  ].map(([label, value]) => ({ label, ...cell(value) }));
  for (const u of p.under_review || []) rows.push({ label: u.label, state: "review", text: "Under review" });
  return rows;
}

/** Comparison table rows: the union of every compared product's fields; gaps say "Not specified". */
export function compareRows(products) {
  const core = [
    ["Printed title", (p) => displayTitle(p)], ["Category", (p) => p.category], ["Brand", (p) => p.brand], ["CAT NR", (p) => p.cat_nr],
    ["ORD NR", (p) => p.ord_nr], ["Size (inch)", (p) => p.dimensions_inch], ["Size (mm)", (p) => p.dimensions_mm],
    ["Box quantity", (p) => (p.box_qty == null ? null : String(p.box_qty))],
  ];
  const priced = products.some((p) => p.price);
  const keys = [];
  const labels = new Map();
  for (const p of products) {
    for (const s of [...(p.specs || []), ...(p.under_review || [])]) {
      if (!labels.has(s.key)) { labels.set(s.key, s.label); keys.push(s.key); }
    }
  }
  const rows = core.map(([label, get]) => ({ label, cells: products.map((p) => cell(get(p))) }));
  if (priced) rows.push({ label: "MRP (₹, incl. all taxes)", cells: products.map((p) => (p.price ? cell(inr(p.price.mrp)) : { state: "missing", text: "Ask for a quote" })) });
  for (const key of keys) {
    rows.push({
      label: labels.get(key),
      cells: products.map((p) => {
        const s = (p.specs || []).find((x) => x.key === key);
        if (s) return cell(s.value);
        if ((p.under_review || []).some((u) => u.key === key)) return { state: "review", text: "Under review" };
        return cell(null);
      }),
    });
  }
  rows.push({ label: "Source", cells: products.map((p) => cell(`${p.catalogue?.title}, printed page ${p.printed_page ?? "not printed"} (PDF page ${p.page})`)) });
  rows.push({ label: "Review status", cells: products.map((p) => cell(p.status_label)) });
  return rows;
}

// ---------------------------------------------------------------- quotation (prepared locally only)

// ---------------------------------------------------------------- product links

/** A product's own link on this site: "#p-<id>" after the page address (ids are letters, digits, dots,
 *  dashes and underscores, so they stay readable). Relative, so it works on every domain. */
export function productHash(id) {
  return `#p-${encodeURIComponent(id)}`;
}

/** The product id in a "#p-<id>" link, or "" for any other address. */
export function idFromHash(hash) {
  if (!String(hash || "").startsWith("#p-")) return "";
  try { return decodeURIComponent(hash.slice(3)); } catch { return ""; }
}

export function parseQty(v) {
  const s = String(v ?? "").trim();
  if (!/^\d+$/.test(s)) return null;
  const n = Number(s);
  return n >= 1 && n <= MAX_QTY ? n : null;
}

/** Lines, units, invalid quantities; with byId also the MRP total of the lines that have a price. */
export function quoteTotals(items, byId = null) {
  const valid = items.map((i) => parseQty(i.qty)).filter((q) => q != null);
  const out = { lines: items.length, units: valid.reduce((a, b) => a + b, 0), invalid: items.length - valid.length };
  if (byId) {
    let mrp = 0, priced = 0;
    for (const it of items) {
      const p = byId.get(it.id), q = parseQty(it.qty);
      if (p?.price && q != null) { mrp += p.price.mrp * q; priced += 1; }
    }
    out.mrp = Math.round(mrp * 100) / 100;
    out.priced = priced;
  }
  return out;
}

/** A quote line's MRP: each and for the quantity, or null without a price. */
export function lineMrp(p, qty) {
  if (!p?.price) return null;
  const q = parseQty(qty);
  return { each: p.price.mrp, amount: q == null ? null : Math.round(p.price.mrp * q * 100) / 100 };
}

export function validateQuote(items, contact) {
  const errors = {};
  if (!items.length) errors.items = "Add at least one product to your quote.";
  for (const i of items) {
    if (parseQty(i.qty) == null) errors[`qty:${i.id}`] = `Enter a whole number from 1 to ${MAX_QTY}.`;
  }
  if (!String(contact.name ?? "").trim()) errors.name = "Enter your name.";
  const email = String(contact.email ?? "").trim();
  if (!email) errors.email = "Enter your email address.";
  else if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)) errors.email = "Enter a valid email address, like name@company.com.";
  return errors;
}

function productLine(p) {
  const where = `${p.catalogue?.title}, printed page ${p.printed_page ?? "not printed"} (PDF page ${p.page})`;
  return { code: p.cat_nr || "Not specified", ord: p.ord_nr || "Not printed in catalogue", heading: displayTitle(p) || "", where };
}

const MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
const pad2 = (n) => String(n).padStart(2, "0");

/** When the request was prepared, in the device's own time: "21 Oct 2026, 14:18 (UTC+05:30)". */
export function quoteTime(when) {
  const off = -when.getTimezoneOffset(), a = Math.abs(off);
  return `${when.getDate()} ${MONTHS[when.getMonth()]} ${when.getFullYear()}, ${pad2(when.getHours())}:${pad2(when.getMinutes())} `
    + `(UTC${off < 0 ? "-" : "+"}${pad2(Math.floor(a / 60))}:${pad2(a % 60)})`;
}

/** The request's own reference, from the time it was prepared (also the download file name). */
export function quoteRef(when) {
  return `QR-${when.getFullYear()}${pad2(when.getMonth() + 1)}${pad2(when.getDate())}-${pad2(when.getHours())}${pad2(when.getMinutes())}`;
}

export function quoteText(items, byId, contact, when = new Date(), { sent = false } = {}) {
  const t = quoteTotals(items, byId);
  const lines = [
    "GROZ QUOTATION REQUEST",
    sent ? `Sent to ${QUOTE_TO} from this catalogue website, which is not the official GROZ website.`
      : "Prepared on this catalogue website, which is not the official GROZ website. Not sent to anyone.",
    `Your reference: ${quoteRef(when)}`,
    `Prepared: ${quoteTime(when)}`,
    "",
    "CONTACT",
    ...[["Name", contact.name], ["Company", contact.company], ["Email", contact.email], ["Phone", contact.phone],
        ["Country", contact.country], ["Delivery location", contact.location], ["Prices in", currencyName(contact.currency)]]
      .filter(([, v]) => String(v ?? "").trim()).map(([k, v]) => `${k}: ${String(v).trim()}`),
    "",
    "PRODUCTS",
  ];
  items.forEach((it, n) => {
    const p = byId.get(it.id);
    if (!p) return;
    const l = productLine(p);
    lines.push(`${n + 1}. ${l.code}  |  ORD NR ${l.ord}  |  Quantity ${parseQty(it.qty) ?? "invalid"}`);
    if (l.heading) lines.push(`   ${l.heading}`);
    const m = lineMrp(p, it.qty);
    lines.push(m ? `   MRP ${inr(m.each)} each${m.amount != null ? `, ${inr(m.amount)} for ${parseQty(it.qty)}` : ""} (incl. all taxes)`
      : "   MRP: not in the price list, ask for a quote");
    lines.push(`   Source: ${l.where}`);
  });
  lines.push("", `Total: ${t.lines} product line${t.lines === 1 ? "" : "s"}, ${t.units} unit${t.units === 1 ? "" : "s"}`);
  if (t.priced) lines.push(`MRP total: ${inr(t.mrp)} for the ${t.priced === t.lines ? "" : `${t.priced} priced `}line${t.priced === 1 ? "" : "s"} (incl. all taxes)`);
  if (String(contact.notes ?? "").trim()) lines.push("", "NOTES", String(contact.notes).trim());
  lines.push("", "Product data was extracted from GROZ catalogues and has not been verified. Please confirm codes, order numbers and specifications with GROZ.");
  if (t.priced) lines.push(PRICE_NOTE);
  return lines.join("\n");
}

const html = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);

/** The quote table's MRP cell: the amount for the quantity, and the price each below it. */
function mrpCell(m) {
  if (!m) return '<span style="color:#8a5a00">Ask</span>';
  return m.amount != null
    ? `<b>${html(inr(m.amount))}</b><div style="color:#6a6a70;font-size:10px">${html(inr(m.each))} each</div>`
    : html(inr(m.each));
}

/**
 * The request as a formatted document. Inline styles only, so it looks the same on screen, on paper
 * and pasted into an email. `screen` adds the product pictures, the logo and the phone layout hooks
 * (site.css .qd); the email copy leaves them out, as an email cannot load pictures from this site.
 */
export function quoteHtml(items, byId, contact, when = new Date(), { screen = true, sent = false } = {}) {
  const t = quoteTotals(items, byId);
  const val = (k) => String(contact[k] ?? "").trim();
  const label = (s) => `<div style="font-size:9.5px;font-weight:700;letter-spacing:.13em;text-transform:uppercase;color:#c2410c;margin:0 0 5px">${s}</div>`;
  const muted = "color:#6a6a70";
  const cell = "padding:9px 8px;border-bottom:1px solid #e7e7ea;vertical-align:top";
  const head = "padding:7px 8px;font-size:9.5px;font-weight:700;letter-spacing:.09em;text-transform:uppercase;color:#55555b;background:#f5f5f7;border-bottom:2px solid #1d1d1f;text-align:left;white-space:nowrap";
  const rows = items.map((it, n) => {
    const p = byId.get(it.id);
    if (!p) return "";
    const l = productLine(p);
    const src = `${html(p.catalogue?.title)}<br/><span style="${muted}">printed p. ${html(p.printed_page ?? "not printed")} · PDF p. ${html(p.page)}</span>`;
    const pic = screen && p.image?.src
      ? `<img class="qd-pic" src="${html(p.image.thumb || p.image.src)}" alt="" width="46" height="46" style="width:46px;height:46px;object-fit:contain;background:#f5f5f7;border-radius:7px;flex:none"/>` : "";
    const text = `<div style="font-weight:700;font-family:Consolas,ui-monospace,monospace;font-size:12px;overflow-wrap:anywhere">${html(l.code)}</div>`
      + (l.heading ? `<div style="font-size:11.5px;color:#3a3a3f;margin-top:2px">${html(l.heading)}</div>` : "")
      + `<div style="font-size:10.5px;${muted};margin-top:2px">${html(p.category)}</div>`
      + (screen ? `<div class="qd-src-inline" style="display:none;font-size:10.5px;${muted};margin-top:4px">${html(p.catalogue?.title)}, printed p. ${html(p.printed_page ?? "not printed")}</div>` : "");
    const product = pic ? `<div style="display:flex;gap:10px;align-items:flex-start">${pic}<div style="min-width:0">${text}</div></div>` : text;
    const ord = p.ord_nr ? html(p.ord_nr) : '<span style="color:#8a5a00">Not printed in catalogue</span>';
    return `<tr style="break-inside:avoid"><td style="${cell};${muted};width:22px">${n + 1}</td><td style="${cell}">${product}</td>`
      + `<td style="${cell};font-family:Consolas,ui-monospace,monospace;white-space:nowrap">${ord}</td>`
      + `<td class="qd-src" style="${cell};font-size:11px">${src}</td>`
      + `<td style="${cell};text-align:right;font-weight:700;font-size:13px">${parseQty(it.qty) ?? "—"}</td>`
      + `<td style="${cell};text-align:right;white-space:nowrap;font-size:11.5px">${mrpCell(lineMrp(p, it.qty))}</td></tr>`;
  }).join("");
  const who = ["company", "email", "phone"].map((k) => val(k)).filter(Boolean).map((v) => `<div>${html(v)}</div>`).join("");
  const plural = (n, w) => `${n} ${w}${n === 1 ? "" : "s"}`;
  const place = [val("location"), val("country")].filter(Boolean).join(", ");
  const money = currencyName(contact.currency);
  return `<div class="qd" style="font-family:'Ubuntu Sans',Arial,Helvetica,sans-serif;color:#1d1d1f;font-size:12px;line-height:1.45;letter-spacing:0">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="border-collapse:collapse"><tr>
<td style="vertical-align:bottom;padding-right:12px"><div style="font-size:20px;font-weight:750;letter-spacing:-.02em">Quotation request</div>
<div style="font-size:11px;${muted}">for GROZ products</div></td>
<td style="vertical-align:bottom;text-align:right;font-size:11px;${muted}">Ref. ${quoteRef(when)}<br/>${quoteTime(when)}</td></tr></table>
<div style="height:3px;background:#f4511e;border-radius:2px;margin:12px 0 18px"></div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="border-collapse:collapse"><tr>
<td style="vertical-align:top;width:55%;padding:0 16px 16px 0">${label("Requested by")}<div style="font-size:13px;font-weight:700">${html(val("name"))}</div>${who}</td>
<td style="vertical-align:top;padding:0 0 16px">${place ? `${label("Delivery")}<div style="margin-bottom:10px">${html(place)}</div>` : ""}${label("Summary")}<div>${plural(t.lines, "product line")} · ${plural(t.units, "unit")}</div>${money ? `<div>Prices in ${html(money)}</div>` : ""}</td>
</tr></table>
<table width="100%" cellpadding="0" cellspacing="0" style="border-collapse:collapse">
<thead><tr><th style="${head}">#</th><th style="${head}">Product</th><th style="${head}">ORD NR</th><th class="qd-src" style="${head}">Catalogue</th><th style="${head};text-align:right">Qty</th><th style="${head};text-align:right">MRP (₹)</th></tr></thead>
<tbody>${rows}</tbody>
<tfoot><tr><td colspan="4" style="padding:10px 8px;text-align:right;font-weight:700">Total units${t.priced ? ` · MRP total${t.priced === t.lines ? "" : ` (${t.priced} priced line${t.priced === 1 ? "" : "s"})`}` : ""}</td><td style="padding:10px 8px;text-align:right;font-weight:800;font-size:14px">${t.units}</td><td style="padding:10px 8px;text-align:right;font-weight:800;font-size:13px;white-space:nowrap">${t.priced ? html(inr(t.mrp)) : "—"}</td></tr></tfoot>
</table>
${t.priced ? `<div style="margin-top:8px;font-size:10.5px;${muted}">${html(PRICE_NOTE)}</div>` : ""}
${val("notes") ? `<div style="margin-top:16px;padding:10px 12px;border-left:3px solid #f4511e;background:#fff6f2;border-radius:0 8px 8px 0">${label("Notes")}<div style="white-space:pre-wrap">${html(val("notes"))}</div></div>` : ""}
<div style="margin-top:20px;padding-top:10px;border-top:1px solid #e7e7ea;font-size:10.5px;${muted}">${sent ? `<b style="color:#1d1d1f">Sent</b> to ${QUOTE_TO} from this catalogue website, which is not the official GROZ website.`
    : '<b style="color:#1d1d1f">Not sent.</b> Prepared on this catalogue website, which is not the official GROZ website; please send it to your GROZ sales contact yourself.'}
Product data was extracted from GROZ catalogues and has not been verified. Please confirm codes, order numbers and specifications with GROZ.</div>
</div>`;
}

/** The request as site/quote.php reads it: the visitor's details and one line per product (no pictures). */
export function quotePayload(items, byId, contact, when = new Date()) {
  const val = (k) => String(contact[k] ?? "").trim();
  return {
    ref: quoteRef(when),
    prepared: quoteTime(when),
    contact: { name: val("name"), company: val("company"), email: val("email"), phone: val("phone"), country: val("country"),
      location: val("location"), currency: val("currency"), notes: val("notes") },
    lines: items.filter((it) => byId.has(it.id)).map((it) => {
      const p = byId.get(it.id);
      return { id: p.id, cat_nr: p.cat_nr || "Not specified", ord_nr: p.ord_nr || "", title: displayTitle(p) || "", category: p.category || "",
        catalogue: p.catalogue?.title || "", printed_page: p.printed_page ?? "", pdf_page: p.page ?? "", qty: parseQty(it.qty) };
    }),
  };
}

function csvCell(v) {
  let s = String(v ?? "");
  if (/^[=+\-@\t\r]/.test(s)) s = `'${s}`; // never let a spreadsheet run a value as a formula
  return `"${s.replace(/"/g, '""')}"`;
}

export function quoteCsv(items, byId) {
  const rows = [["Line", "CAT NR", "ORD NR", "Quantity", "MRP each (INR, incl. taxes)", "MRP amount (INR)", "Printed title", "Catalogue", "Printed page", "PDF page"]];
  items.forEach((it, n) => {
    const p = byId.get(it.id);
    if (!p) return;
    const m = lineMrp(p, it.qty);
    rows.push([n + 1, p.cat_nr ?? "", p.ord_nr ?? "", parseQty(it.qty) ?? "", m ? m.each : "", m?.amount ?? "", displayTitle(p) ?? "", p.catalogue?.title ?? "", p.printed_page ?? "", p.page]);
  });
  return rows.map((r) => r.map(csvCell).join(",")).join("\r\n") + "\r\n";
}

/* Videos and field trials (30 Nov 2026): site/data/proof.json, filled only with real material (videos, trial
   reports and recommendations from the owner's team or GROZ). A product shows a section only when an entry
   names it; nothing is shown otherwise. tools/build_product_pages.py applies the same rules (proof_for). */

/** The 11-character id of a YouTube address (watch, youtu.be, shorts, embed), or null. */
export function youtubeId(url) {
  const m = String(url || "").trim().match(
    /^https?:\/\/(?:www\.|m\.)?(?:youtube\.com\/(?:watch\?(?:[^#]*&)?v=|shorts\/|embed\/|live\/)|youtu\.be\/)([A-Za-z0-9_-]{11})(?:[?&#/].*)?$/);
  return m ? m[1] : null;
}

/** A video file kept with the site (site/videos/). */
export const LOCAL_VIDEO = /^videos\/[A-Za-z0-9._-]+\.(mp4|webm)$/;

const list = (v) => (Array.isArray(v) ? v : v == null || v === "" ? [] : [v]).map((x) => String(x).trim()).filter(Boolean);

/** One entry of proof.json, checked and tidied; null when it is not complete (it is then not shown). */
export function proofEntry(item) {
  if (!item || typeof item !== "object") return null;
  const f = item.for || {};
  const target = { titles: list(f.titles ?? f.title), codes: list(f.codes ?? f.code), categories: list(f.categories ?? f.category) };
  if (!target.titles.length && !target.codes.length && !target.categories.length) return null;
  const text = (k) => (typeof item[k] === "string" ? item[k].trim() : "");
  if (item.type === "video") {
    const url = text("url");
    const yt = youtubeId(url);
    if (!text("title") || (!yt && !LOCAL_VIDEO.test(url))) return null;
    return { type: "video", for: target, title: text("title"), url, youtube: yt,
      kind: text("kind") === "Installation video" ? "Installation video" : "Product video" };
  }
  if (item.type === "trial" || item.type === "recommendation") {
    // who said it, what they said and where the report came from are required: nothing anonymous or unsourced
    if (!text("text") || !text("by") || !text("source")) return null;
    return { type: item.type, for: target, text: text("text"), by: text("by"), place: text("place"), date: text("date"),
      source: text("source") };
  }
  return null;
}

/** The videos and trials that name this product (by its printed title, its CAT NR or its category). */
export function proofFor(p, proof) {
  const out = { videos: [], trials: [] };
  const key = (t) => norm(t).replace(/\s+/g, " ").trim();
  const title = key(displayTitle(p) || "");
  for (const raw of proof?.items || []) {
    const e = proofEntry(raw);
    if (!e) continue;
    const hit = (p.cat_nr && e.for.codes.includes(p.cat_nr)) || e.for.categories.includes(p.category)
      || (title && e.for.titles.some((t) => key(t) === title));
    if (hit) (e.type === "video" ? out.videos : out.trials).push(e);
  }
  return out;
}
