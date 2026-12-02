import pandas as pd


def classify_action_type(endpoint_category: str) -> str:

    if not isinstance(endpoint_category, str):
        return "Other"
    ep = endpoint_category.lower()
    if ep in {"image", "static", "settings", "rapidgrails", "favicon.ico", "amp-helper-frame.html", "plugins"}:
        return "Technical_Asset"
    elif ep in {"home", "site", "browse"}:
        return "1_Discovery"
    elif ep in {"filter", "ajaxfilter", "search"}:
        return "2_Search_Filter"
    elif ep == "product":
        return "3_Product_View"
    elif ep in {"orderadministration", "cart", "checkout"}:
        return "4_Order_Checkout"
    return "Other"


def classify_http_status(status_code: int) -> str:

    if 200 <= status_code < 300:
        return "2xx_Success"
    elif 300 <= status_code < 400:
        return "3xx_Redirect_Cache"
    elif 400 <= status_code < 500:
        return "4xx_Client_Error"
    elif 500 <= status_code < 600:
        return "5xx_Server_Error"
    return "Other"


def classify_traffic_source(referer: str) -> str:

    if not isinstance(referer, str) or referer.strip() in ("", "-"):
        return "Direct_or_Bot"
    ref = referer.lower()
    if "zanbil.ir" in ref:
        return "Internal_Navigation"
    elif any(s in ref for s in ("google.", "bing.", "yahoo.", "yandex.")):
        return "Organic_Search"
    return "External_Referral"


def assign_sessions(df: pd.DataFrame, timeout_minutes: int = 30) -> pd.DataFrame:

    df_sorted = df.sort_values(by=["ip", "user_agent", "timestamp"]).copy()
    timeout_seconds = timeout_minutes * 60

    session_ids = []
    current_session = 0
    prev_ip = prev_ua = prev_ts = None

    for ip, ua, ts in zip(df_sorted["ip"], df_sorted["user_agent"], df_sorted["timestamp"]):
        if ip != prev_ip or ua != prev_ua or (ts - prev_ts).total_seconds() > timeout_seconds:
            current_session += 1
        session_ids.append(f"S_{current_session:06d}")
        prev_ip, prev_ua, prev_ts = ip, ua, ts

    df_sorted["session_id"] = session_ids
    return df_sorted