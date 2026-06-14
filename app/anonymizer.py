import httpx

ANALYZER_URL = "http://192.168.6.51:5001/analyze"
ANONYMIZER_URL = "http://192.168.6.51:5002/anonymize"

async def analyze_text(text: str):
    async with httpx.AsyncClient() as client:
        payload = {"text": text, "language": "en"}
        response = await client.post(ANALYZER_URL, json=payload)
        response.raise_for_status()
        return response.json()

async def anonymize_text(text: str, analysis: list):
    async with httpx.AsyncClient() as client:
        payload = {
            "text": text,
            "anonymizers": {
                "DEFAULT": {
                    "type": "replace",
                    "new_value": "<REDACTED>"
                }
            },
            "entities": [
                {"type": ent["entity_type"]} for ent in analysis
            ]
        }
        response = await client.post(ANONYMIZER_URL, json=payload)
        response.raise_for_status()
        return response.json()
