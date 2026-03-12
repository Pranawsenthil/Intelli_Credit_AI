import logging
from duckduckgo_search import DDGS

logger = logging.getLogger(__name__)

# ---------------------------------------------------------------------------
# 1. Real Web Search — News Headlines
# ---------------------------------------------------------------------------

def search_company_news(company_name, max_results=8):
    """
    Searches the web for recent news headlines related to a company using
    DuckDuckGo. Falls back to a minimal placeholder list if the live
    search fails (e.g. no network, rate-limited).

    Returns:
        list[str]: A list of headline strings.
    """
    try:
        with DDGS() as ddgs:
            # Search for recent news about the company
            results = list(
                ddgs.news(
                    f"{company_name} company financial news",
                    max_results=max_results,
                    region="wt-wt",          # worldwide
                    safesearch="off",
                )
            )
            if results:
                headlines = [r.get("title", "") for r in results if r.get("title")]
                if headlines:
                    logger.info("Fetched %d live headlines for '%s'", len(headlines), company_name)
                    return headlines

        # If news search returned nothing, try a regular web search as backup
        with DDGS() as ddgs:
            results = list(
                ddgs.text(
                    f"{company_name} latest financial news",
                    max_results=max_results,
                    region="wt-wt",
                )
            )
            if results:
                headlines = [r.get("title", "") for r in results if r.get("title")]
                if headlines:
                    logger.info("Fetched %d web-search headlines for '%s'", len(headlines), company_name)
                    return headlines

    except Exception as exc:
        logger.warning("Live search failed for '%s': %s — falling back to placeholder.", company_name, exc)

    # ---------- Fallback: return generic neutral headlines ----------
    return [
        f"No recent news could be retrieved for {company_name}.",
        f"External intelligence unavailable — manual review recommended for {company_name}.",
    ]


# ---------------------------------------------------------------------------
# 2. Sentiment / Risk Scoring on Headlines
# ---------------------------------------------------------------------------

# Weighted keyword lists for more nuanced scoring
_NEGATIVE_KEYWORDS = {
    # Severe (high weight)
    "fraud": 20, "scandal": 20, "bankrupt": 20, "bankruptcy": 20,
    "investigation": 18, "indictment": 18, "criminal": 18,
    # Serious
    "lawsuit": 15, "litigation": 15, "default": 15, "insolvency": 15,
    "penalty": 14, "fine": 12, "sanction": 14, "violation": 14,
    # Concerning
    "loss": 10, "decline": 10, "downturn": 10, "layoff": 10,
    "downgrade": 12, "debt": 8, "restructuring": 8, "warning": 8,
    "probe": 12, "seized": 14, "shutdown": 12,
}

_POSITIVE_KEYWORDS = {
    "growth": -8, "profit": -8, "upgrade": -10, "expansion": -6,
    "partnership": -5, "award": -5, "record revenue": -10,
    "strong earnings": -10, "innovation": -4,
}


def evaluate_news_sentiment(news_headlines):
    """
    Evaluates the sentiment of the news headlines using weighted keyword
    matching. Returns a score 0–100 where higher means higher risk
    (negative news).
    """
    if not news_headlines:
        return 0

    risk_score = 0
    for headline in news_headlines:
        lower = headline.lower()

        for word, weight in _NEGATIVE_KEYWORDS.items():
            if word in lower:
                risk_score += weight

        for word, weight in _POSITIVE_KEYWORDS.items():
            if word in lower:
                risk_score += weight     # weight is already negative

    # Normalise: scale by number of headlines so more headlines don't
    # automatically inflate the score.
    if len(news_headlines) > 1:
        risk_score = int(risk_score / (len(news_headlines) * 0.5))

    return max(0, min(risk_score, 100))   # clamp to 0–100
