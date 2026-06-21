# Syracuse Rental Check Chatbot

A small Python chatbot that helps users understand Syracuse rental-property public-status indicators inspired by the City of Syracuse **Look Before You Rent** tool.

## What it does
The chatbot can answer questions such as:

- “What should I check before renting?”
- “Summarize the rental sample.”
- “Which records have the highest review priority?”
- “What does Certificate of Compliance mean?”
- “Summarize code violations by neighborhood.”

## Data source context
This project is based on the public data categories described by the City of Syracuse Look Before You Rent tool: Rental Registry, Certificate of Compliance, code violations, and unfit-premise status. The included CSV is an anonymized research sample matching those public fields. Do not use it as the official property record.

Official users should verify any property-specific detail in the City’s actual Look Before You Rent tool.

## Why this project matters
Renters often need to understand whether a property has compliance or code-enforcement issues before signing a lease. This chatbot demonstrates how civic data can be summarized responsibly without exposing unnecessary personal information or creating unfair conclusions about neighborhoods or landlords.

## Project structure

```text
Syracuse_Rental_Check_Chatbot/
├── app.py
├── requirements.txt
├── data/
│   └── syracuse_rental_status_sample.csv
├── src/
│   ├── chatbot.py
│   ├── data_loader.py
│   ├── guardrails.py
│   └── risk_engine.py
├── prompts/
│   └── system_prompt.md
├── reports/
│   └── final_report.md
└── tests/
    └── test_risk_engine.py
```

## How to run

```bash
pip install -r requirements.txt
python app.py
```

## Example questions

```text
help
summarize the rental sample
what should I check before renting?
which records have the highest review priority?
what does certificate of compliance mean?
summarize code violations by neighborhood
```

## Ethical limitations

This chatbot is for research and tenant education only. It is not legal advice, not a safety guarantee, and not a substitute for the official City of Syracuse tool or the Division of Code Enforcement.

The prototype intentionally avoids exact addresses and owner names.
