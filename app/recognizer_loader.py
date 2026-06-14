import spacy
from presidio_analyzer import (
    AnalyzerEngine,
    EntityRecognizer,
    RecognizerResult
)
from app.custom_recognizers.customer_id_recognizer import CustomerIdRecognizer


# ---------------------------------------------------------
# ML Recognizer (spaCy model)
# ---------------------------------------------------------
class ProjectNameRecognizer(EntityRecognizer):
    """
    ML-based recognizer for PROJECT_NAME using a trained spaCy model.
    """

    def __init__(self, model_path="model/project_ner/model-best"):
        super().__init__(supported_entities=["PROJECT_NAME"])
        self.model_path = model_path

        try:
            self.nlp = spacy.load(model_path)
            print(f"[ML RECOGNIZER] Loaded spaCy model: {model_path}")
        except Exception as e:
            self.nlp = None
            print(f"[ML RECOGNIZER] Failed to load model at {model_path}: {e}")

    def load(self):
        return self

    def analyze(self, text, entities, nlp_artifacts=None):
        """
        Return a list of RecognizerResult objects.
        Presidio requires RecognizerResult, NOT dicts.
        """
        if not self.nlp:
            return []

        doc = self.nlp(text)
        results = []

        for ent in doc.ents:
            if ent.label_ == "PROJECT_NAME":
                results.append(
                    RecognizerResult(
                        entity_type="PROJECT_NAME",
                        start=ent.start_char,
                        end=ent.end_char,
                        score=0.85  # placeholder confidence
                    )
                )

        return results


# ---------------------------------------------------------
# Analyzer Loader
# ---------------------------------------------------------
def load_analyzer_with_custom_recognizers():
    """
    Creates a Presidio AnalyzerEngine and registers:
    - Regex recognizers
    - ML recognizers (spaCy)
    """

    analyzer = AnalyzerEngine()

    # 1. Add regex recognizer
    analyzer.registry.add_recognizer(CustomerIdRecognizer())
    print("[REGEX] CustomerIdRecognizer loaded")

    # 2. Add ML recognizer
    ml_recognizer = ProjectNameRecognizer()
    if ml_recognizer.nlp:
        analyzer.registry.add_recognizer(ml_recognizer)
        print("[ML] ProjectNameRecognizer loaded")
    else:
        print("[ML] ProjectNameRecognizer skipped (model missing)")

    return analyzer
