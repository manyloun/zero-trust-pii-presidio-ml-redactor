from app.custom_recognizers.customer_id_recognizer import CustomerIdRecognizer

def test_customer_id_regex():
    rec = CustomerIdRecognizer()
    text = "Customer ID is CUST-123456"
    results = rec.analyze(text, ["CUSTOMER_ID"])

    assert len(results) == 1
    assert results[0].entity_type == "CUSTOMER_ID"
    assert results[0].start == text.index("CUST-123456")
    assert results[0].end == text.index("CUST-123456") + len("CUST-123456")
