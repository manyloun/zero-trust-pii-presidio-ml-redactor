from presidio_anonymizer import AnonymizerEngine
from app.recognizer_loader import load_analyzer_with_custom_recognizers

def test_redaction():
    analyzer = load_analyzer_with_custom_recognizers()
    anonymizer = AnonymizerEngine()

    text = "The Falcon Ridge project is delayed. Customer ID is CUST-123456."

    results = analyzer.analyze(text=text, language="en")
    redacted = anonymizer.anonymize(text=text, analyzer_results=results)

    assert "<PROJECT_NAME>" in redacted.text
    assert "<CUSTOMER_ID>" in redacted.text
