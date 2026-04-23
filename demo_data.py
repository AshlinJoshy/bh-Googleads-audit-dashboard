"""
Realistic demo data for the dashboard when no Google Ads API is configured.
Represents a Dubai real estate company running Google Ads in April 2026.
"""
import random

random.seed(42)

CAMPAIGNS = [
    {"id": "1001", "name": "Buyers - Dubai Properties", "cost": 18450.00, "clicks": 6820, "impressions": 142000, "conversions": 87},
    {"id": "1002", "name": "Rentals - Apartments & Villas", "cost": 12300.00, "clicks": 4950, "impressions": 98000, "conversions": 62},
    {"id": "1003", "name": "Off Plan - New Developments", "cost": 9870.00, "clicks": 3210, "impressions": 76000, "conversions": 41},
    {"id": "1004", "name": "Sellers - Property Valuation", "cost": 6540.00, "clicks": 2180, "impressions": 54000, "conversions": 28},
    {"id": "1005", "name": "Brand - Betterhomes", "cost": 4120.00, "clicks": 3900, "impressions": 87000, "conversions": 19},
    {"id": "1006", "name": "Landlords - Property Management", "cost": 3870.00, "clicks": 1540, "impressions": 38000, "conversions": 22},
    {"id": "1007", "name": "Careers - Join Our Team", "cost": 1890.00, "clicks": 980, "impressions": 24000, "conversions": 14},
]

KEYWORDS_RAW = [
    # Buyers
    ("buy apartment dubai", "1001", "Buyers - Dubai Properties", "Search - Dubai Apartments", "EXACT", 2100, 780, 32100, 9),
    ("property for sale dubai", "1001", "Buyers - Dubai Properties", "Search - Dubai Apartments", "BROAD", 1870, 690, 28400, 8),
    ("buy villa dubai", "1001", "Buyers - Dubai Properties", "Search - Dubai Villas", "PHRASE", 1650, 540, 22100, 7),
    ("dubai apartments for sale", "1001", "Buyers - Dubai Properties", "Search - Dubai Apartments", "BROAD", 1420, 480, 19800, 6),
    ("buy property in dubai", "1001", "Buyers - Dubai Properties", "Search - Dubai Apartments", "PHRASE", 1180, 420, 17200, 5),
    ("property investment dubai", "1001", "Buyers - Dubai Properties", "Search - Investment", "BROAD", 980, 350, 14300, 4),
    ("buy flat dubai", "1001", "Buyers - Dubai Properties", "Search - Dubai Apartments", "EXACT", 870, 310, 12700, 4),
    ("real estate investment dubai", "1001", "Buyers - Dubai Properties", "Search - Investment", "PHRASE", 760, 270, 11100, 3),
    ("buy house dubai", "1001", "Buyers - Dubai Properties", "Search - Dubai Villas", "BROAD", 650, 230, 9400, 3),
    ("investment property dubai", "1001", "Buyers - Dubai Properties", "Search - Investment", "EXACT", 540, 190, 7800, 2),
    ("dubai real estate for sale", "1001", "Buyers - Dubai Properties", "Search - Dubai Apartments", "BROAD", 480, 170, 6900, 2),
    ("property buyer dubai", "1001", "Buyers - Dubai Properties", "Search - Dubai Apartments", "PHRASE", 420, 150, 6100, 2),
    # Tenants
    ("apartment for rent dubai", "1002", "Rentals - Apartments & Villas", "Search - Apartments", "EXACT", 1900, 710, 29200, 8),
    ("villa for rent dubai", "1002", "Rentals - Apartments & Villas", "Search - Villas", "PHRASE", 1600, 580, 23900, 7),
    ("flat to rent dubai", "1002", "Rentals - Apartments & Villas", "Search - Apartments", "BROAD", 1300, 490, 20100, 6),
    ("dubai rental apartments", "1002", "Rentals - Apartments & Villas", "Search - Apartments", "BROAD", 1100, 400, 16400, 5),
    ("rent apartment dubai", "1002", "Rentals - Apartments & Villas", "Search - Apartments", "PHRASE", 980, 360, 14700, 4),
    ("studios for rent dubai", "1002", "Rentals - Apartments & Villas", "Search - Studios", "EXACT", 820, 300, 12300, 3),
    ("rent villa dubai", "1002", "Rentals - Apartments & Villas", "Search - Villas", "BROAD", 710, 260, 10600, 3),
    ("cheap apartments for rent dubai", "1002", "Rentals - Apartments & Villas", "Search - Budget", "BROAD", 590, 220, 9000, 2),
    ("short term rental dubai", "1002", "Rentals - Apartments & Villas", "Search - Short Term", "PHRASE", 480, 180, 7400, 2),
    ("long term rental dubai", "1002", "Rentals - Apartments & Villas", "Search - Long Term", "EXACT", 420, 160, 6500, 2),
    # Off Plan
    ("off plan property dubai", "1003", "Off Plan - New Developments", "Search - Off Plan", "EXACT", 1800, 580, 23800, 6),
    ("new development dubai", "1003", "Off Plan - New Developments", "Search - New Projects", "PHRASE", 1540, 490, 20100, 5),
    ("buy off plan dubai", "1003", "Off Plan - New Developments", "Search - Off Plan", "BROAD", 1290, 420, 17200, 4),
    ("payment plan property dubai", "1003", "Off Plan - New Developments", "Search - Payment Plans", "PHRASE", 1080, 340, 13900, 4),
    ("new launch dubai property", "1003", "Off Plan - New Developments", "Search - New Projects", "BROAD", 870, 280, 11400, 3),
    ("under construction apartments dubai", "1003", "Off Plan - New Developments", "Search - Off Plan", "EXACT", 760, 240, 9900, 3),
    ("property developer dubai", "1003", "Off Plan - New Developments", "Search - Developers", "PHRASE", 640, 200, 8200, 2),
    ("pre launch property dubai", "1003", "Off Plan - New Developments", "Search - New Projects", "BROAD", 540, 170, 6900, 2),
    # Sellers
    ("sell property dubai", "1004", "Sellers - Property Valuation", "Search - Sellers", "EXACT", 1200, 390, 16000, 5),
    ("property valuation dubai", "1004", "Sellers - Property Valuation", "Search - Valuation", "PHRASE", 1040, 340, 13900, 4),
    ("how much is my property worth dubai", "1004", "Sellers - Property Valuation", "Search - Valuation", "BROAD", 870, 280, 11500, 3),
    ("list property for sale dubai", "1004", "Sellers - Property Valuation", "Search - Sellers", "PHRASE", 720, 230, 9400, 3),
    ("sell apartment dubai", "1004", "Sellers - Property Valuation", "Search - Sellers", "EXACT", 580, 190, 7700, 2),
    ("free property valuation dubai", "1004", "Sellers - Property Valuation", "Search - Valuation", "BROAD", 490, 160, 6500, 2),
    ("sell villa dubai", "1004", "Sellers - Property Valuation", "Search - Sellers", "PHRASE", 420, 140, 5700, 2),
    # Landlords
    ("rent out property dubai", "1006", "Landlords - Property Management", "Search - Landlords", "EXACT", 980, 310, 12700, 4),
    ("property management dubai", "1006", "Landlords - Property Management", "Search - Management", "PHRASE", 840, 270, 10900, 3),
    ("landlord services dubai", "1006", "Landlords - Property Management", "Search - Landlords", "BROAD", 680, 220, 8900, 3),
    ("let property dubai", "1006", "Landlords - Property Management", "Search - Landlords", "EXACT", 540, 170, 7000, 2),
    ("rental yield dubai", "1006", "Landlords - Property Management", "Search - Investment", "PHRASE", 450, 145, 5900, 2),
    ("property management company dubai", "1006", "Landlords - Property Management", "Search - Management", "BROAD", 380, 122, 4900, 1),
    # Career
    ("real estate jobs dubai", "1007", "Careers - Join Our Team", "Search - Jobs", "EXACT", 580, 290, 11900, 5),
    ("property consultant jobs dubai", "1007", "Careers - Join Our Team", "Search - Jobs", "PHRASE", 480, 240, 9900, 4),
    ("estate agent careers dubai", "1007", "Careers - Join Our Team", "Search - Careers", "BROAD", 380, 190, 7800, 3),
    ("real estate vacancies dubai", "1007", "Careers - Join Our Team", "Search - Vacancies", "EXACT", 290, 145, 5900, 2),
    ("join real estate company dubai", "1007", "Careers - Join Our Team", "Search - Jobs", "PHRASE", 160, 80, 3300, 1),
    # Brand / Generic
    ("betterhomes", "1005", "Brand - Betterhomes", "Brand", "EXACT", 920, 870, 35800, 6),
    ("betterhomes dubai", "1005", "Brand - Betterhomes", "Brand", "EXACT", 780, 740, 30400, 5),
    ("betterhomes real estate", "1005", "Brand - Betterhomes", "Brand", "PHRASE", 640, 600, 24600, 4),
    ("dubai real estate", "1005", "Brand - Betterhomes", "Generic", "BROAD", 560, 420, 17200, 3),
    ("dubai property", "1005", "Brand - Betterhomes", "Generic", "BROAD", 480, 360, 14800, 3),
    ("real estate dubai", "1005", "Brand - Betterhomes", "Generic", "PHRASE", 420, 310, 12700, 2),
    ("properties in dubai", "1005", "Brand - Betterhomes", "Generic", "BROAD", 320, 240, 9800, 2),
    # Multi-category overlaps (buyer + off plan)
    ("buy off plan apartment dubai", "1003", "Off Plan - New Developments", "Search - Off Plan Buyers", "PHRASE", 640, 210, 8600, 2),
    ("purchase new development dubai", "1003", "Off Plan - New Developments", "Search - Off Plan Buyers", "BROAD", 520, 170, 6900, 2),
    # Multi-category (landlord + investment buyer)
    ("buy to let dubai", "1001", "Buyers - Dubai Properties", "Search - Investment", "EXACT", 480, 160, 6600, 2),
]

SEARCH_TERMS_RAW = [
    # Buyers
    ("buy 2 bedroom apartment dubai marina", "1001", "Buyers - Dubai Properties", "Search - Dubai Apartments", 540, 210, 8600, 3),
    ("apartments for sale in dubai marina", "1001", "Buyers - Dubai Properties", "Search - Dubai Apartments", 490, 190, 7800, 2),
    ("buy villa in palm jumeirah", "1001", "Buyers - Dubai Properties", "Search - Dubai Villas", 430, 170, 6900, 2),
    ("purchase property dubai hills", "1001", "Buyers - Dubai Properties", "Search - Dubai Apartments", 380, 150, 6100, 2),
    ("investing in dubai real estate 2026", "1001", "Buyers - Dubai Properties", "Search - Investment", 340, 130, 5300, 1),
    ("buy apartment downtown dubai", "1001", "Buyers - Dubai Properties", "Search - Dubai Apartments", 310, 120, 4900, 1),
    ("cheap apartments for sale dubai", "1001", "Buyers - Dubai Properties", "Search - Dubai Apartments", 280, 110, 4500, 1),
    ("freehold property dubai for expats", "1001", "Buyers - Dubai Properties", "Search - Dubai Apartments", 250, 97, 3900, 1),
    # Tenants
    ("2 bedroom apartment for rent dubai", "1002", "Rentals - Apartments & Villas", "Search - Apartments", 480, 190, 7800, 2),
    ("studio flat to rent dubai marina", "1002", "Rentals - Apartments & Villas", "Search - Studios", 420, 165, 6800, 2),
    ("villa for rent jumeirah", "1002", "Rentals - Apartments & Villas", "Search - Villas", 390, 154, 6300, 2),
    ("affordable apartments rent dubai jvc", "1002", "Rentals - Apartments & Villas", "Search - Budget", 360, 142, 5800, 1),
    ("monthly rent apartment dubai", "1002", "Rentals - Apartments & Villas", "Search - Apartments", 330, 130, 5300, 1),
    ("furnished flat rent dubai", "1002", "Rentals - Apartments & Villas", "Search - Apartments", 300, 118, 4800, 1),
    ("short term apartment rental dubai", "1002", "Rentals - Apartments & Villas", "Search - Short Term", 270, 106, 4300, 1),
    ("rent 3 bed villa dubai", "1002", "Rentals - Apartments & Villas", "Search - Villas", 240, 95, 3900, 1),
    # Off Plan
    ("off plan apartments dubai 2026", "1003", "Off Plan - New Developments", "Search - Off Plan", 420, 136, 5600, 2),
    ("new development apartments dubai", "1003", "Off Plan - New Developments", "Search - New Projects", 380, 123, 5000, 1),
    ("off plan villa dubai payment plan", "1003", "Off Plan - New Developments", "Search - Payment Plans", 350, 113, 4600, 1),
    ("buy off plan apartment dubai marina", "1003", "Off Plan - New Developments", "Search - Off Plan Buyers", 320, 104, 4200, 1),
    ("new project launching dubai 2026", "1003", "Off Plan - New Developments", "Search - New Projects", 290, 93, 3800, 1),
    ("property with installment plan dubai", "1003", "Off Plan - New Developments", "Search - Payment Plans", 260, 84, 3400, 1),
    # Sellers
    ("how much can i sell my apartment for dubai", "1004", "Sellers - Property Valuation", "Search - Valuation", 310, 100, 4100, 1),
    ("property valuation dubai marina", "1004", "Sellers - Property Valuation", "Search - Valuation", 280, 90, 3700, 1),
    ("sell my villa dubai", "1004", "Sellers - Property Valuation", "Search - Sellers", 250, 81, 3300, 1),
    ("list apartment for sale dubai", "1004", "Sellers - Property Valuation", "Search - Sellers", 220, 71, 2900, 1),
    # Landlords
    ("rent out my apartment in dubai", "1006", "Landlords - Property Management", "Search - Landlords", 290, 93, 3800, 1),
    ("property management company dubai fees", "1006", "Landlords - Property Management", "Search - Management", 260, 84, 3400, 1),
    ("how to rent out property in dubai", "1006", "Landlords - Property Management", "Search - Landlords", 230, 74, 3000, 1),
    ("rental yield dubai 2026", "1006", "Landlords - Property Management", "Search - Investment", 200, 65, 2600, 1),
    # Career
    ("real estate agent jobs dubai 2026", "1007", "Careers - Join Our Team", "Search - Jobs", 210, 105, 4300, 2),
    ("property broker jobs dubai", "1007", "Careers - Join Our Team", "Search - Jobs", 180, 90, 3700, 1),
    ("estate agent vacancies dubai", "1007", "Careers - Join Our Team", "Search - Vacancies", 150, 75, 3100, 1),
    # Brand
    ("betterhomes dubai property", "1005", "Brand - Betterhomes", "Brand", 430, 407, 16700, 3),
    ("betterhomes real estate agent", "1005", "Brand - Betterhomes", "Brand", 380, 360, 14800, 2),
    ("betterhomes properties", "1005", "Brand - Betterhomes", "Brand", 330, 313, 12800, 2),
    ("dubai property market 2026", "1005", "Brand - Betterhomes", "Generic", 280, 210, 8600, 2),
    ("dubai real estate agency", "1005", "Brand - Betterhomes", "Generic", 240, 180, 7400, 1),
]


def get_demo_campaigns():
    return [dict(c) for c in CAMPAIGNS]


def get_demo_keywords(campaign_ids=None):
    result = []
    for row in KEYWORDS_RAW:
        kw, cid, camp, adg, mt, cost, clicks, impr, conv = row
        if campaign_ids and cid not in campaign_ids:
            continue
        ctr = round((clicks / impr * 100), 2) if impr else 0
        cpc = round(cost / clicks, 2) if clicks else 0
        result.append({
            "keyword": kw,
            "campaign_id": cid,
            "campaign": camp,
            "ad_group": adg,
            "match_type": mt,
            "cost": cost,
            "clicks": clicks,
            "impressions": impr,
            "conversions": conv,
            "ctr": ctr,
            "cpc": cpc,
        })
    return result


def get_demo_search_terms(campaign_ids=None):
    result = []
    for row in SEARCH_TERMS_RAW:
        term, cid, camp, adg, cost, clicks, impr, conv = row
        if campaign_ids and cid not in campaign_ids:
            continue
        ctr = round((clicks / impr * 100), 2) if impr else 0
        cpc = round(cost / clicks, 2) if clicks else 0
        result.append({
            "keyword": term,
            "campaign_id": cid,
            "campaign": camp,
            "ad_group": adg,
            "match_type": "N/A",
            "cost": cost,
            "clicks": clicks,
            "impressions": impr,
            "conversions": conv,
            "ctr": ctr,
            "cpc": cpc,
        })
    return result
