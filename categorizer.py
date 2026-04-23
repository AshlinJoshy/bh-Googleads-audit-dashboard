import re
from typing import List, Dict, Tuple

CATEGORIES: Dict[str, Dict] = {
    "buyers": {
        "name": "Buyers",
        "color": "#10b981",
        "icon": "🏠",
        "patterns": [
            r"\bbuy\b", r"\bbuying\b", r"\bpurchas\w*", r"\bfor sale\b",
            r"\bproperty for sale\b", r"\bapartment for sale\b", r"\bvilla for sale\b",
            r"\bflat for sale\b", r"\bhouse for sale\b", r"\bstudio for sale\b",
            r"\btownhouse for sale\b", r"\bpenthouse for sale\b",
            r"\bproperty buyer\b", r"\bhome buyer\b", r"\bfirst.?time buyer\b",
            r"\bbuy apartment\b", r"\bbuy villa\b", r"\bbuy flat\b",
            r"\bbuy house\b", r"\bbuy townhouse\b", r"\bbuy penthouse\b",
            r"\bproperty investment\b", r"\breal estate investment\b",
            r"\binvest\w* in property\b", r"\binvestment property\b",
            r"\bproperty investor\b", r"\bbuy to let\b",
            r"\bresale\b", r"\bsecondary market\b", r"\bready property\b",
        ],
    },
    "sellers": {
        "name": "Sellers",
        "color": "#3b82f6",
        "icon": "💰",
        "patterns": [
            r"\bsell\b", r"\bselling\b", r"\bsell property\b",
            r"\blist\w* (?:my )?property\b", r"\bproperty valuation\b",
            r"\bmarket valuation\b", r"\bhow much is my (?:property|home|apartment|villa)\b",
            r"\bsell apartment\b", r"\bsell villa\b", r"\bsell house\b",
            r"\bsell flat\b", r"\bproperty listing\b", r"\blist for sale\b",
            r"\bestimate (?:my )?property\b", r"\bproperty value\b",
            r"\bselling price\b", r"\bproperty price\b", r"\bsell my home\b",
            r"\bget valuation\b", r"\bfree valuation\b",
        ],
    },
    "landlords": {
        "name": "Landlords",
        "color": "#f59e0b",
        "icon": "🔑",
        "patterns": [
            r"\blandlord\b", r"\brent out\b", r"\blet (?:out )?property\b",
            r"\blist (?:property )?for rent\b", r"\bproperty management\b",
            r"\brental management\b", r"\brental income\b",
            r"\bproperty to let\b", r"\bletting agent\b",
            r"\bproperty manager\b", r"\bmanage (?:my )?property\b",
            r"\btenancy management\b", r"\brent(?:ing)? out\b",
            r"\bproperty yield\b", r"\brental yield\b",
            r"\bpassive income property\b", r"\bproperty portfolio\b",
            r"\bmaintenance service\b",
        ],
    },
    "off_plan": {
        "name": "Off Plan",
        "color": "#8b5cf6",
        "icon": "🏗️",
        "patterns": [
            r"\boff.?plan\b", r"\boffplan\b", r"\bnew development\b",
            r"\bnew project\b", r"\bunder construction\b",
            r"\bnew launch\b", r"\bpre.?launch\b", r"\bhandover\b",
            r"\bpayment plan\b", r"\binstalment plan\b", r"\binstallment plan\b",
            r"\bnew build\b", r"\bnewly built\b", r"\bnew homes\b",
            r"\bdeveloper\b", r"\bproperty developer\b",
            r"\blaunch\w* (?:price|offer)\b", r"\beoi\b", r"\bexpression of interest\b",
            r"\bpost handover\b", r"\bnew tower\b", r"\bnew residence\b",
        ],
    },
    "tenants": {
        "name": "Tenants",
        "color": "#ef4444",
        "icon": "🏡",
        "patterns": [
            r"\bfor rent\b", r"\bto rent\b", r"\brental\b",
            r"\bapartment for rent\b", r"\bvilla for rent\b",
            r"\bflat (?:to|for) rent\b", r"\bhouse for rent\b",
            r"\bstudio for rent\b", r"\bbed\w* for rent\b",
            r"\broom for rent\b", r"\bshort.?term rental\b",
            r"\blong.?term rental\b", r"\bmonthly rental\b",
            r"\brent (?:an )?apartment\b", r"\bfind (?:a )?rental\b",
            r"\brenting\b", r"\btenant\b", r"\btenants?\b",
            r"\blooking (?:for|to (?:rent|lease))\b",
            r"\bproperty for lease\b", r"\blease apartment\b",
            r"\bcheap rent\b", r"\baffordable (?:rent|rental)\b",
        ],
    },
    "career": {
        "name": "Career",
        "color": "#06b6d4",
        "icon": "💼",
        "patterns": [
            r"\bjobs?\b", r"\bcareer\w*\b", r"\bvacanc\w*\b",
            r"\bhiring\b", r"\brecruitment\b", r"\bjoin (?:our team|us)\b",
            r"\bwork with us\b", r"\bestate agent job\w*\b",
            r"\bproperty consultant job\w*\b", r"\bbroker job\w*\b",
            r"\bsales agent\b", r"\breal estate job\w*\b",
            r"\bproperty job\w*\b", r"\bemploy\w*\b",
            r"\bwork(?:ing)? at\b", r"\bopening\w*\b",
            r"\bapply\b", r"\bjob opportunit\w*\b",
        ],
    },
}

GENERIC_PATTERNS = [
    r"\breal estate\b", r"\bproperty\b", r"\bproperties\b",
    r"\bapartment\b", r"\bvilla\b", r"\bflat\b", r"\bhome\b",
    r"\bhouse\b", r"\bstudio\b", r"\bdubai\b", r"\babu dhabi\b",
    r"\bsharjah\b", r"\buae\b", r"\bemirates\b", r"\bbetterhomes\b",
]


def _compile_patterns(patterns: List[str]) -> List[re.Pattern]:
    return [re.compile(p, re.IGNORECASE) for p in patterns]


_compiled: Dict[str, List[re.Pattern]] = {
    key: _compile_patterns(cat["patterns"]) for key, cat in CATEGORIES.items()
}
_generic_compiled = _compile_patterns(GENERIC_PATTERNS)


def score_keyword(text: str) -> Dict[str, float]:
    """Return a score (0-1) for each category."""
    text = text.lower()
    scores: Dict[str, float] = {}
    for key, patterns in _compiled.items():
        hits = sum(1 for p in patterns if p.search(text))
        scores[key] = hits / len(patterns)
    return scores


def categorize(text: str, threshold: float = 0.0) -> Tuple[str, List[str]]:
    """
    Returns (primary_category, list_of_all_matching_categories).
    primary_category is 'generic' when nothing matches.
    """
    scores = score_keyword(text)
    matches = sorted(
        [(k, v) for k, v in scores.items() if v > threshold and any(p.search(text) for p in _compiled[k])],
        key=lambda x: x[1],
        reverse=True,
    )
    if not matches:
        return "generic", []
    primary = matches[0][0]
    all_cats = [m[0] for m in matches]
    return primary, all_cats


def categorize_list(items: List[Dict], text_field: str = "keyword") -> List[Dict]:
    """Categorize a list of dicts that each have a text_field."""
    result = []
    for item in items:
        text = item.get(text_field, "")
        primary, all_cats = categorize(text)
        result.append({
            **item,
            "primary_category": primary,
            "categories": all_cats if all_cats else ["generic"],
        })
    return result


def get_category_meta(key: str) -> Dict:
    if key == "generic":
        return {"name": "Generic / Brand", "color": "#6b7280", "icon": "🔍"}
    return CATEGORIES.get(key, {"name": key.title(), "color": "#6b7280", "icon": "❓"})


def all_category_keys() -> List[str]:
    return list(CATEGORIES.keys()) + ["generic"]
