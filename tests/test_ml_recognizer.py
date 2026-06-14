from app.recognizer_loader import ProjectNameRecognizer

def test_project_name_ml():
    rec = ProjectNameRecognizer("model/project_ner/model-best")
    text = "We approved Operation Blue Sky yesterday."

    results = rec.analyze(text, ["PROJECT_NAME"])

    assert len(results) == 1
    assert results[0].entity_type == "PROJECT_NAME"
    assert results[0].start >= 0
    assert results[0].end > results[0].start
