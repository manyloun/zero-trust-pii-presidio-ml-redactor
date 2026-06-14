import pytest
from app.client import analyze_text
from app.sample_data import SAMPLE_TEXTS

@pytest.mark.asyncio
async def test_batch_inputs():
    texts = SAMPLE_TEXTS["batch"]

    results = []
    for t in texts:
        r = await analyze_text(t)
        results.append(r)

    assert len(results) == len(texts)
    for r in results:
        assert isinstance(r, list)
