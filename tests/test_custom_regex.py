import pytest
from app.client import analyze_text
from app.sample_data import SAMPLE_TEXTS

@pytest.mark.asyncio
async def test_custom_invoice_and_customer_id():
    result = await analyze_text(SAMPLE_TEXTS["finance"])

    entities = [e["entity_type"] for e in result]

    assert "CUSTOMER_ID" in entities
