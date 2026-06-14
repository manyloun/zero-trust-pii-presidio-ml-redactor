import json
import spacy
from spacy.tokens import Doc, DocBin
from spacy.training.iob_utils import iob_to_biluo, biluo_tags_to_spans

def main():
    nlp = spacy.blank("en")

    train_db = DocBin()
    dev_db = DocBin()

    with open("assets/raw_training_data.jsonl", "r", encoding="utf-8") as f:
        lines = [line.strip() for line in f if line.strip()]
        for i, line in enumerate(lines):
            data = json.loads(line)
            words = data["tokens"]["orth"]
            tags = data["tokens"]["ner"]
            
            # reconstruct spaces
            text = data["text"]
            spaces = []
            pos = 0
            for word in words:
                pos += len(word)
                if pos < len(text) and text[pos] == " ":
                    spaces.append(True)
                    pos += 1
                else:
                    spaces.append(False)
            
            doc = Doc(nlp.vocab, words=words, spaces=spaces)
            biluo = iob_to_biluo(tags)
            doc.ents = biluo_tags_to_spans(doc, biluo)
            
            # Split roughly 75% / 25% or in this case 3 for train, 1 for dev
            if i < max(1, len(lines) - 1):
                train_db.add(doc)
            else:
                dev_db.add(doc)

    train_db.to_disk("training/train.spacy")
    dev_db.to_disk("training/dev.spacy")
    print("Converted successfully.")

if __name__ == "__main__":
    main()
