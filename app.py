import os
import io
import csv
from flask import Flask, render_template, jsonify, request
from categorizer import categorize_list, get_category_meta, all_category_keys, CATEGORIES
import google_ads_service as gads
import demo_data

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 32 * 1024 * 1024  # 32 MB upload limit


# ── helpers ──────────────────────────────────────────────────────────────────

def _build_response(keywords_raw, search_terms_raw, campaigns_raw):
    keywords = categorize_list(keywords_raw, text_field="keyword")
    search_terms = categorize_list(search_terms_raw, text_field="keyword")

    cat_keys = all_category_keys()
    cat_meta = {k: get_category_meta(k) for k in cat_keys}

    # Aggregate spend / clicks by primary category
    spend_by_cat = {k: 0.0 for k in cat_keys}
    clicks_by_cat = {k: 0 for k in cat_keys}
    impr_by_cat = {k: 0 for k in cat_keys}
    conv_by_cat = {k: 0.0 for k in cat_keys}

    for kw in keywords:
        c = kw["primary_category"]
        spend_by_cat[c] = spend_by_cat.get(c, 0.0) + kw.get("cost", 0)
        clicks_by_cat[c] = clicks_by_cat.get(c, 0) + kw.get("clicks", 0)
        impr_by_cat[c] = impr_by_cat.get(c, 0) + kw.get("impressions", 0)
        conv_by_cat[c] = conv_by_cat.get(c, 0.0) + kw.get("conversions", 0)

    # Category overlap matrix (for chord / Venn)
    overlap = {}
    for kw in keywords:
        cats = kw.get("categories", [kw["primary_category"]])
        for i, a in enumerate(cats):
            for b in cats[i:]:
                key = tuple(sorted([a, b]))
                overlap[key] = overlap.get(key, 0) + kw.get("cost", 0)

    overlap_list = [
        {"from": k[0], "to": k[1], "value": round(v, 2)}
        for k, v in overlap.items()
        if k[0] != k[1]
    ]

    return {
        "campaigns": campaigns_raw,
        "keywords": keywords,
        "search_terms": search_terms,
        "spend_by_category": {k: round(v, 2) for k, v in spend_by_cat.items()},
        "clicks_by_category": clicks_by_cat,
        "impressions_by_category": impr_by_cat,
        "conversions_by_category": {k: round(v, 2) for k, v in conv_by_cat.items()},
        "category_overlap": overlap_list,
        "category_meta": cat_meta,
        "source": "live" if gads.is_configured() else "demo",
    }


# ── routes ───────────────────────────────────────────────────────────────────

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/status")
def api_status():
    return jsonify({"google_ads_configured": gads.is_configured()})


@app.route("/api/campaigns")
def api_campaigns():
    date_from = request.args.get("date_from", "2026-04-01")
    date_to = request.args.get("date_to", "2026-04-30")

    if gads.is_configured():
        camps = gads.get_campaigns(date_from, date_to)
    else:
        camps = demo_data.get_demo_campaigns()

    return jsonify(camps)


@app.route("/api/data")
def api_data():
    date_from = request.args.get("date_from", "2026-04-01")
    date_to = request.args.get("date_to", "2026-04-30")
    campaign_ids_param = request.args.get("campaign_ids", "")
    campaign_ids = [c.strip() for c in campaign_ids_param.split(",") if c.strip()] or None

    if gads.is_configured():
        keywords_raw = gads.get_keywords(date_from, date_to, campaign_ids)
        search_terms_raw = gads.get_search_terms(date_from, date_to, campaign_ids)
        campaigns_raw = gads.get_campaigns(date_from, date_to)
    else:
        keywords_raw = demo_data.get_demo_keywords(campaign_ids)
        search_terms_raw = demo_data.get_demo_search_terms(campaign_ids)
        campaigns_raw = demo_data.get_demo_campaigns()

    return jsonify(_build_response(keywords_raw, search_terms_raw, campaigns_raw))


@app.route("/api/upload-csv", methods=["POST"])
def api_upload_csv():
    """
    Accept a Google Ads keyword or search-term CSV export.
    Expected columns (case-insensitive):
      Keyword / Search term, Campaign, Ad group, Match type,
      Impressions, Clicks, Cost, Conversions
    """
    f = request.files.get("file")
    if not f:
        return jsonify({"error": "No file uploaded"}), 400

    content = f.read().decode("utf-8-sig")
    reader = csv.DictReader(io.StringIO(content))

    def _col(row, *names):
        for n in names:
            for k in row:
                if k.strip().lower() == n.lower():
                    return row[k].strip()
        return ""

    def _float(v):
        try:
            return float(str(v).replace(",", "").replace("--", "0"))
        except Exception:
            return 0.0

    records = []
    for row in reader:
        kw = _col(row, "keyword", "search term", "keyword text")
        if not kw or kw.startswith("--"):
            continue
        records.append({
            "keyword": kw,
            "campaign": _col(row, "campaign"),
            "campaign_id": _col(row, "campaign id"),
            "ad_group": _col(row, "ad group"),
            "match_type": _col(row, "match type"),
            "cost": _float(_col(row, "cost", "spend")),
            "clicks": int(_float(_col(row, "clicks"))),
            "impressions": int(_float(_col(row, "impressions"))),
            "conversions": _float(_col(row, "conversions")),
            "ctr": _float(_col(row, "ctr").replace("%", "")),
            "cpc": _float(_col(row, "avg. cpc", "average cpc", "cpc")),
        })

    if not records:
        return jsonify({"error": "No valid rows found in CSV"}), 400

    result = _build_response(records, [], [])
    return jsonify(result)


if __name__ == "__main__":
    app.run(debug=True, port=5000)
