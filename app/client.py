import httpx
from app.recognizer_loader import load_analyzer_with_custom_recognizers

# Load analyzer with custom recognizers
analyzer = load_analyzer_with_custom_recognizers()

ANONYMIZER_URL = "http://192.168.6.51:5002/anonymize"


async def analyze_text(text: str):
    """
    Run Presidio Analyzer (local Python engine).
    """
    results = analyzer.analyze(text=text, language="en")

    # Convert Presidio objects → dict
    entities = []
    for r in results:
        entities.append({
            "start": r.start,
            "end": r.end,
            "entity_type": r.entity_type,
            "score": r.score
        })

    return entities


async def anonymize_text(text: str, analysis):
    """
    Call Presidio Anonymizer with normalized analyzer results.
    """

    # Normalize analyzer output (Windows sometimes wraps in dict)
    if isinstance(analysis, dict) and "entities" in analysis:
        analysis = analysis["entities"]

    async with httpx.AsyncClient() as client:
        payload = {
            "text": text,
            "analyzer_results": analysis,
            "anonymizers": {
                "DEFAULT": {
                    "type": "replace",
                    "new_value": "<REDACTED>"
                }
            }
        }

        response = await client.post(ANONYMIZER_URL, json=payload)
        response.raise_for_status()
        return response.json()
