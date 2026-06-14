import pytest
from app.client import analyze_text
from app.sample_data import SAMPLE_TEXTS

@pytest.mark.asyncio
async def test_basic_pii_detection():
    result = await analyze_text(SAMPLE_TEXTS["simple"])

    entities = [e["entity_type"] for e in result]

    assert "PERSON" in entities
    assert "EMAIL_ADDRESS" in entities
