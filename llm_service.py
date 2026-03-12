import json
import os
import re
import logging

from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

logger = logging.getLogger(__name__)

# ---------------------------------------------------------------------------
# Gemini API setup
# ---------------------------------------------------------------------------
_GEMINI_AVAILABLE = False
_model = None

try:
    import google.generativeai as genai

    _api_key = os.getenv("GEMINI_API_KEY", "")
    if _api_key:
        genai.configure(api_key=_api_key)
        _model = genai.GenerativeModel("gemini-2.0-flash")
        _GEMINI_AVAILABLE = True
        logger.info("Gemini API configured successfully.")
    else:
        logger.warning("GEMINI_API_KEY not set — LLM service will use fallback mock logic.")
except ImportError:
    logger.warning("google-generativeai package not installed — using fallback mock logic.")
except Exception as exc:
    logger.warning("Gemini setup failed (%s) — using fallback mock logic.", exc)


# ---------------------------------------------------------------------------
# Structured prompt sent to Gemini
# ---------------------------------------------------------------------------
_ANALYSIS_PROMPT = """You are a senior credit analyst. Analyze the following financial document text and provide a structured assessment.

DOCUMENT TEXT:
\"\"\"
{text}
\"\"\"

Respond ONLY with valid JSON in exactly this format (no extra text, no markdown fencing):
{{
    "summary": "<A 2-4 sentence executive summary of the company's financial health, highlighting key strengths and concerns>",
    "financial_ratios": {{
        "debt_to_equity": <number or null if not determinable>,
        "current_ratio": <number or null if not determinable>,
        "ebitda_margin": "<percentage string like '12%' or 'N/A' if not determinable>"
    }},
    "ratio_health": "<exactly one of: Low Risk, Moderate Risk, High Risk>"
}}

Rules:
- Extract ACTUAL numbers from the document when possible.
- If a ratio cannot be determined, use null for numbers or "N/A" for strings.
- Base your ratio_health on the overall financial picture: debt levels, profitability, liquidity.
- "Low Risk" = strong financials; "Moderate Risk" = some concerns; "High Risk" = significant distress signals.
"""


# ---------------------------------------------------------------------------
# Main analysis function
# ---------------------------------------------------------------------------

def analyze_document_with_llm(text):
    """
    Analyzes financial document text using Google Gemini LLM.
    Falls back to heuristic-based mock analysis if the API is unavailable.

    Returns:
        dict with keys: "summary", "financial_ratios", "ratio_health"
    """
    # Normalize input
    if isinstance(text, dict):
        text = text.get("full_text", "")
    elif text is None:
        text = ""
    else:
        text = str(text)

    # ── Try real Gemini analysis ──────────────────────────────────
    if _GEMINI_AVAILABLE and text.strip():
        try:
            # Truncate very long documents to stay within token limits
            truncated = text[:12000] if len(text) > 12000 else text
            prompt = _ANALYSIS_PROMPT.format(text=truncated)

            response = _model.generate_content(prompt)
            raw = response.text.strip()

            # Strip markdown code fences if Gemini wraps the JSON
            raw = re.sub(r"^```(?:json)?\s*", "", raw)
            raw = re.sub(r"\s*```$", "", raw)

            parsed = json.loads(raw)

            # Validate and sanitise the parsed response
            result = _validate_response(parsed)
            logger.info("Gemini analysis completed successfully.")
            return result

        except json.JSONDecodeError as exc:
            logger.warning("Gemini returned invalid JSON (%s) — falling back.", exc)
        except Exception as exc:
            logger.warning("Gemini call failed (%s) — falling back.", exc)

    # ── Fallback: heuristic mock logic ────────────────────────────
    return _mock_analysis(text)


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _validate_response(parsed):
    """Ensure the parsed Gemini response has the exact structure we need."""
    result = {
        "summary": str(parsed.get("summary", "Analysis could not be completed.")),
        "financial_ratios": {},
        "ratio_health": "Moderate Risk",
    }

    # Financial ratios
    ratios = parsed.get("financial_ratios", {})
    if isinstance(ratios, dict):
        dte = ratios.get("debt_to_equity")
        cr = ratios.get("current_ratio")
        em = ratios.get("ebitda_margin", "N/A")

        result["financial_ratios"] = {
            "debt_to_equity": round(float(dte), 2) if dte is not None else "N/A",
            "current_ratio": round(float(cr), 2) if cr is not None else "N/A",
            "ebitda_margin": str(em) if em is not None else "N/A",
        }

    # Ratio health
    health = str(parsed.get("ratio_health", "Moderate Risk"))
    if health in ("Low Risk", "Moderate Risk", "High Risk"):
        result["ratio_health"] = health
    else:
        result["ratio_health"] = "Moderate Risk"

    return result


def _mock_analysis(text):
    """Original heuristic fallback when Gemini is unavailable."""
    response = {
        "summary": (
            "This document outlines the recent financial performance of the company. "
            "It highlights operational metrics and provides an overview of current "
            "liabilities and growth trajectories."
        ),
        "financial_ratios": {
            "debt_to_equity": 1.5,
            "current_ratio": 1.2,
            "ebitda_margin": "12%",
        },
        "ratio_health": "Moderate Risk",
    }

    text_lower = text.lower()

    if "profit" in text_lower or "growth" in text_lower:
        response["summary"] = (
            "The document indicates strong financial health with noted profit margins "
            "and positive growth trajectories. Liquidity appears stable."
        )
        response["financial_ratios"]["debt_to_equity"] = 0.8
        response["financial_ratios"]["current_ratio"] = 2.1
        response["financial_ratios"]["ebitda_margin"] = "24%"
        response["ratio_health"] = "Low Risk"

    elif "loss" in text_lower or "debt" in text_lower or "bankruptcy" in text_lower:
        response["summary"] = (
            "The company's financials show significant distress, highlighting "
            "considerable debt loads and recent operating losses. Solvency is a "
            "major concern."
        )
        response["financial_ratios"]["debt_to_equity"] = 3.5
        response["financial_ratios"]["current_ratio"] = 0.7
        response["financial_ratios"]["ebitda_margin"] = "-5%"
        response["ratio_health"] = "High Risk"

    return response
