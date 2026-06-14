from app.recognizer_loader import load_analyzer_with_custom_recognizers

def test_analyzer_combined():
    analyzer = load_analyzer_with_custom_recognizers()

    text = "The Falcon Ridge project is delayed. Customer ID is CUST-123456."
    results = analyzer.analyze(text=text, language="en")

    entity_types = {r.entity_type for r in results}

    assert "PROJECT_NAME" in entity_types
    assert "CUSTOMER_ID" in entity_types
