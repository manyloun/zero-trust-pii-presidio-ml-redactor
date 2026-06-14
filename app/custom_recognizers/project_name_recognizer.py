from presidio_analyzer import EntityRecognizer
import spacy

class ProjectNameRecognizer(EntityRecognizer):
    """
    Uses a spaCy NER model to detect internal project names.
    """

    def __init__(self, model_path="model/project_ner"):
        super().__init__(supported_entities=["PROJECT_NAME"])
        self.nlp = spacy.load(model_path)

    def analyze(self, text, entities, nlp_artifacts):
        doc = self.nlp(text)
        results = []

        for ent in doc.ents:
            if ent.label_ == "PROJECT_NAME":
                results.append(
                    self.result(
                        entity_type="PROJECT_NAME",
                        start=ent.start_char,
                        end=ent.end_char,
                        score=0.85
                    )
                )

        return results
