"""
Google Ads API service.

Requires google-ads.yaml in project root (copy from google-ads.yaml.template).
If credentials are not configured, the app falls back to demo/CSV data.
"""
import os
import yaml
from typing import List, Dict, Optional

_CLIENT = None
_CUSTOMER_ID = None


def _get_client():
    global _CLIENT, _CUSTOMER_ID
    if _CLIENT is not None:
        return _CLIENT, _CUSTOMER_ID

    config_path = os.path.join(os.path.dirname(__file__), "google-ads.yaml")
    if not os.path.exists(config_path):
        return None, None

    try:
        from google.ads.googleads.client import GoogleAdsClient  # type: ignore

        _CLIENT = GoogleAdsClient.load_from_storage(config_path)
        with open(config_path) as f:
            cfg = yaml.safe_load(f)
        _CUSTOMER_ID = str(cfg.get("login_customer_id", "")).replace("-", "")
        return _CLIENT, _CUSTOMER_ID
    except Exception as exc:
        print(f"[google_ads] Could not initialise client: {exc}")
        return None, None


def is_configured() -> bool:
    client, _ = _get_client()
    return client is not None


def _micros_to_currency(micros: int) -> float:
    return round(micros / 1_000_000, 2)


def _run_query(gaql: str, customer_id: str) -> list:
    client, _ = _get_client()
    ga_service = client.get_service("GoogleAdsService")
    response = ga_service.search_stream(customer_id=customer_id, query=gaql)
    rows = []
    for batch in response:
        for row in batch.results:
            rows.append(row)
    return rows


def get_campaigns(date_from: str, date_to: str) -> List[Dict]:
    client, customer_id = _get_client()
    if client is None:
        return []

    gaql = f"""
        SELECT
            campaign.id,
            campaign.name,
            campaign.status,
            metrics.cost_micros,
            metrics.clicks,
            metrics.impressions,
            metrics.conversions
        FROM campaign
        WHERE segments.date BETWEEN '{date_from}' AND '{date_to}'
          AND campaign.status = 'ENABLED'
        ORDER BY metrics.cost_micros DESC
    """
    rows = _run_query(gaql, customer_id)
    result = []
    for row in rows:
        result.append({
            "id": str(row.campaign.id),
            "name": row.campaign.name,
            "status": row.campaign.status.name,
            "cost": _micros_to_currency(row.metrics.cost_micros),
            "clicks": row.metrics.clicks,
            "impressions": row.metrics.impressions,
            "conversions": row.metrics.conversions,
        })
    return result


def get_keywords(
    date_from: str,
    date_to: str,
    campaign_ids: Optional[List[str]] = None,
) -> List[Dict]:
    client, customer_id = _get_client()
    if client is None:
        return []

    campaign_filter = ""
    if campaign_ids:
        ids = ", ".join(campaign_ids)
        campaign_filter = f"AND campaign.id IN ({ids})"

    gaql = f"""
        SELECT
            campaign.id,
            campaign.name,
            ad_group.name,
            ad_group_criterion.keyword.text,
            ad_group_criterion.keyword.match_type,
            metrics.cost_micros,
            metrics.clicks,
            metrics.impressions,
            metrics.conversions,
            metrics.ctr,
            metrics.average_cpc
        FROM keyword_view
        WHERE segments.date BETWEEN '{date_from}' AND '{date_to}'
          AND campaign.status = 'ENABLED'
          AND ad_group.status = 'ENABLED'
          AND ad_group_criterion.status NOT IN ('REMOVED', 'PAUSED')
          {campaign_filter}
        ORDER BY metrics.cost_micros DESC
        LIMIT 5000
    """
    rows = _run_query(gaql, customer_id)
    result = []
    for row in rows:
        result.append({
            "keyword": row.ad_group_criterion.keyword.text,
            "match_type": row.ad_group_criterion.keyword.match_type.name,
            "campaign_id": str(row.campaign.id),
            "campaign": row.campaign.name,
            "ad_group": row.ad_group.name,
            "cost": _micros_to_currency(row.metrics.cost_micros),
            "clicks": row.metrics.clicks,
            "impressions": row.metrics.impressions,
            "conversions": row.metrics.conversions,
            "ctr": round(row.metrics.ctr * 100, 2),
            "cpc": _micros_to_currency(row.metrics.average_cpc),
        })
    return result


def get_search_terms(
    date_from: str,
    date_to: str,
    campaign_ids: Optional[List[str]] = None,
) -> List[Dict]:
    client, customer_id = _get_client()
    if client is None:
        return []

    campaign_filter = ""
    if campaign_ids:
        ids = ", ".join(campaign_ids)
        campaign_filter = f"AND campaign.id IN ({ids})"

    gaql = f"""
        SELECT
            campaign.id,
            campaign.name,
            ad_group.name,
            search_term_view.search_term,
            metrics.cost_micros,
            metrics.clicks,
            metrics.impressions,
            metrics.conversions,
            metrics.ctr,
            metrics.average_cpc
        FROM search_term_view
        WHERE segments.date BETWEEN '{date_from}' AND '{date_to}'
          AND campaign.status = 'ENABLED'
          {campaign_filter}
        ORDER BY metrics.cost_micros DESC
        LIMIT 5000
    """
    rows = _run_query(gaql, customer_id)
    result = []
    for row in rows:
        result.append({
            "keyword": row.search_term_view.search_term,
            "campaign_id": str(row.campaign.id),
            "campaign": row.campaign.name,
            "ad_group": row.ad_group.name,
            "cost": _micros_to_currency(row.metrics.cost_micros),
            "clicks": row.metrics.clicks,
            "impressions": row.metrics.impressions,
            "conversions": row.metrics.conversions,
            "ctr": round(row.metrics.ctr * 100, 2),
            "cpc": _micros_to_currency(row.metrics.average_cpc),
        })
    return result
