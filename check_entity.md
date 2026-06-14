Here you go, Phet — a clean, production‑ready **Markdown file** that includes:

- A human‑readable **description** of every Presidio entity  
- A full **JSON block** listing all entities in a structured format  

No tokenization, no rehydration — just the redaction‑only catalog you asked for.

---

# **Presidio Entity Catalog**
This document lists all PII entities supported by Presidio Analyzer out‑of‑the‑box.  
Each entity includes a short description and a JSON representation suitable for configuration, testing, or documentation.

---

## 🧍 **Personal Identifiers**




### Description
Names, demographics, and personal attributes that identify an individual.

```json
{
  "personal_identifiers": [
    { "entity": "PERSON", "description": "Full person names" },
    { "entity": "FIRST_NAME", "description": "Given names" },
    { "entity": "LAST_NAME", "description": "Family names" },
    { "entity": "AGE", "description": "Age references" },
    { "entity": "DATE_OF_BIRTH", "description": "Birth dates" },
    { "entity": "GENDER", "description": "Gender references" }
  ]
}
```

---

## 📞 **Contact Information**




### Description
Communication identifiers and network‑based contact information.

```json
{
  "contact_information": [
    { "entity": "EMAIL_ADDRESS", "description": "Email addresses" },
    { "entity": "PHONE_NUMBER", "description": "Telephone numbers" },
    { "entity": "IP_ADDRESS", "description": "IPv4 or IPv6 addresses" },
    { "entity": "MAC_ADDRESS", "description": "Device MAC addresses" },
    { "entity": "URL", "description": "Web URLs" },
    { "entity": "DOMAIN_NAME", "description": "Internet domain names" }
  ]
}
```

---

## 🏠 **Location & Address**




### Description
Geographic and postal identifiers.

```json
{
  "location_identifiers": [
    { "entity": "LOCATION", "description": "General location references" },
    { "entity": "CITY", "description": "City names" },
    { "entity": "STATE", "description": "State or province names" },
    { "entity": "COUNTRY", "description": "Country names" },
    { "entity": "ZIP_CODE", "description": "Postal ZIP codes" },
    { "entity": "ADDRESS", "description": "Full addresses" },
    { "entity": "STREET_ADDRESS", "description": "Street-level addresses" },
    { "entity": "PO_BOX", "description": "PO Box identifiers" },
    { "entity": "COORDINATES", "description": "Latitude/longitude pairs" }
  ]
}
```

---

## 💳 **Financial Identifiers**




### Description
Banking and payment‑related identifiers.

```json
{
  "financial_identifiers": [
    { "entity": "CREDIT_CARD", "description": "Credit card numbers" },
    { "entity": "IBAN_CODE", "description": "International bank account numbers" },
    { "entity": "SWIFT_CODE", "description": "SWIFT/BIC codes" },
    { "entity": "ROUTING_NUMBER", "description": "Bank routing numbers" },
    { "entity": "BANK_ACCOUNT", "description": "Bank account numbers" }
  ]
}
```

---

## 🧾 **Government IDs**




### Description
Government‑issued identification numbers.

```json
{
  "government_ids": [
    { "entity": "US_SSN", "description": "US Social Security Number" },
    { "entity": "US_PASSPORT", "description": "US passport number" },
    { "entity": "US_ITIN", "description": "US Individual Taxpayer Identification Number" },
    { "entity": "US_DRIVER_LICENSE", "description": "US driver's license number" },
    { "entity": "US_VISA", "description": "US visa number" },
    { "entity": "US_GREEN_CARD", "description": "US permanent resident card number" },
    { "entity": "US_TAXPAYER_ID", "description": "US taxpayer identification number" }
  ]
}
```

---

## 🌍 **International IDs**




### Description
Non‑US identification numbers.

```json
{
  "international_ids": [
    { "entity": "PASSPORT", "description": "Generic passport numbers" },
    { "entity": "NATIONAL_ID", "description": "National identity numbers" },
    { "entity": "DRIVER_LICENSE", "description": "Non-US driver's license numbers" },
    { "entity": "HEALTH_INSURANCE_ID", "description": "Health insurance identifiers" }
  ]
}
```

---

## 🏥 **Medical / Health**




### Description
Healthcare‑related identifiers.

```json
{
  "medical_identifiers": [
    { "entity": "MEDICAL_LICENSE", "description": "Medical practitioner license numbers" },
    { "entity": "DEA_NUMBER", "description": "US Drug Enforcement Administration number" },
    { "entity": "NPI", "description": "National Provider Identifier" },
    { "entity": "MRN", "description": "Medical Record Number" }
  ]
}
```

---

## 🧪 **Sensitive Personal Attributes**




### Description
Highly sensitive personal characteristics.

```json
{
  "sensitive_attributes": [
    { "entity": "RELIGION", "description": "Religious affiliation" },
    { "entity": "ETHNICITY", "description": "Ethnic background" },
    { "entity": "POLITICAL_AFFILIATION", "description": "Political alignment" },
    { "entity": "HEALTH_CONDITION", "description": "Medical conditions" },
    { "entity": "DISABILITY", "description": "Disability references" },
    { "entity": "SEXUAL_ORIENTATION", "description": "Sexual orientation" }
  ]
}
```

---

## 🧑‍💼 **Employment / Professional**




### Description
Work‑related identifiers.

```json
{
  "employment_identifiers": [
    { "entity": "EMPLOYER", "description": "Employer names" },
    { "entity": "OCCUPATION", "description": "Occupations" },
    { "entity": "JOB_TITLE", "description": "Job titles" },
    { "entity": "ORGANIZATION", "description": "Organization names" }
  ]
}
```

---

## 🔐 **Credentials / Security**




### Description
Authentication and access identifiers.

```json
{
  "security_identifiers": [
    { "entity": "USERNAME", "description": "Usernames" },
    { "entity": "PASSWORD", "description": "Passwords" },
    { "entity": "SECRET_KEY", "description": "Secret keys" },
    { "entity": "API_KEY", "description": "API keys" },
    { "entity": "CRYPTO_WALLET", "description": "Cryptocurrency wallet addresses" }
  ]
}
```

---

## 🔢 **Codes / Numbers**




### Description
Device, vehicle, and account identifiers.

```json
{
  "code_identifiers": [
    { "entity": "ACCOUNT_NUMBER", "description": "Generic account numbers" },
    { "entity": "LICENSE_PLATE", "description": "Vehicle license plates" },
    { "entity": "VIN", "description": "Vehicle Identification Number" },
    { "entity": "IMEI", "description": "Mobile device IMEI number" },
    { "entity": "SERIAL_NUMBER", "description": "Device serial numbers" }
  ]
}
```

---

## 🧩 **Miscellaneous**




### Description
General contextual identifiers.

```json
{
  "miscellaneous": [
    { "entity": "DATE_TIME", "description": "Dates and timestamps" },
    { "entity": "EVENT", "description": "Event names" },
    { "entity": "LANGUAGE", "description": "Language references" },
    { "entity": "ORIGIN", "description": "Place of origin references" }
  ]
}
```

---

If you want, I can also generate:

- **A strict redaction profile** (redact everything)  
- **A balanced profile** (keep non‑sensitive entities)  
- **A domain‑specific profile** (healthcare, finance, contracts)  

Just tell me which one you want next.