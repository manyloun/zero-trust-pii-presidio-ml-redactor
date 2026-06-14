# PII Redaction Service

A Zero-Trust data governance service for detecting and redacting Personally Identifiable Information (PII) using Microsoft Presidio and custom NLP models.

## Zero-Trust Data Governance

This project adheres to the strictest data security principles:

- ✔ No PII leaves your VPC
- ✔ No PII touches a third‑party API
- ✔ No PII is logged
- ✔ No PII is stored
- ✔ No PII is visible to anyone except you
- ✔ No PII is accessible to your boss, coworkers, or other services
- ✔ No PII is used to train any model
- ✔ No PII is ever transmitted over the public internet

**This is zero‑trust data governance.**

## Custom ML Recognizers (spaCy)

In this project, we extend the base capabilities of Presidio using custom Machine Learning models. 

Specifically, within the `model/project_ner/` directory, a custom `spaCy` model is trained to recognize `PROJECT_NAME` entities. This is a great example of supervised Machine Learning. We leverage `spaCy` for this because it allows for powerful **"string search with context"** — recognizing specific project names not just by matching literal characters, but by analyzing how they are used within the semantic context of a sentence.

## Setting Up Presidio (Docker on Ubuntu)

The core Presidio Analyzer and Anonymizer engines run securely within your own infrastructure. For this project, they are configured to run as standalone Docker containers on an Ubuntu server.

### How to set it up yourself

To host your own private Presidio instances on an Ubuntu server, follow these steps:

1. **Install Docker** (if not already installed)
   Ensure Docker is installed on your Ubuntu machine:
   ```bash
   sudo apt update
   sudo apt install docker.io
   sudo systemctl start docker
   sudo systemctl enable docker
   ```

2. **Run the Analyzer Container**
   Run the official Microsoft Presidio Analyzer image. We map it to port `5001` to avoid conflicts:
   ```bash
   sudo docker run -d --name presidio-analyzer -p 5001:3000 mcr.microsoft.com/presidio-analyzer
   ```

3. **Run the Anonymizer Container**
   Run the official Microsoft Presidio Anonymizer image. We map it to port `5002`:
   ```bash
   sudo docker run -d --name presidio-anonymizer -p 5002:3000 mcr.microsoft.com/presidio-anonymizer
   ```

Once deployed, your Python application can interact directly with these REST endpoints (e.g., `http://<your-ubuntu-ip>:5001/analyze` and `http://<your-ubuntu-ip>:5002/anonymize`), keeping all data analysis strictly internal.

## Testing

The project is fully tested using `pytest`. You can run the test suite via:

```bash
pytest -q
```
