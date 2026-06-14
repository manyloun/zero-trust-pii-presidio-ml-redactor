from presidio_analyzer import Pattern, PatternRecognizer

class CustomerIdRecognizer(PatternRecognizer):
    """
    Detects customer IDs of the form CUST-123456
    """

    def __init__(self):
        patterns = [
            Pattern(
                name="customer_id_pattern",
                regex=r"CUST-\d{6}",
                score=0.8
            )
        ]

        super().__init__(
            supported_entity="CUSTOMER_ID",
            patterns=patterns,
            context=["customer", "account", "id", "cust"]
        )
