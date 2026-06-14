from presidio_analyzer import Pattern, PatternRecognizer

class CustomerMultiRecognizer(PatternRecognizer):
    """
    Detects multiple customer ID formats:
    - CUST-123456
    - CID-987654
    - C-12345
    """

    def __init__(self):
        patterns = [
            Pattern("cust_long", r"CUST-\d{6}", 0.8),
            Pattern("cust_mid", r"CID-\d{6}", 0.75),
            Pattern("cust_short", r"C-\d{5}", 0.7)
        ]

        super().__init__(
            supported_entity="CUSTOMER_ID",
            patterns=patterns,
            context=["customer", "account", "id", "cid", "cust"]
        )
