FNOL Claims Processing Agent — Synapx Assessment
Overview

This project implements an intelligent backend service for processing First Notice of Loss (FNOL) automobile insurance claims, developed as part of the Synapx technical assessment.

The service ingests FNOL PDF documents, extracts structured claim data, validates mandatory fields, identifies missing information, and routes claims to the appropriate processing workflow. The solution emphasizes accuracy, explainability, cost awareness, and production resilience, aligning with real-world insurance operations.

🏗️ System Architecture

The application is built using FastAPI and follows a clean, modular architecture:

API Layer – Handles FNOL PDF ingestion and responses

Extraction Engine – Extracts structured claim data using deterministic rules with optional AI assistance

Validation Layer – Identifies missing or incomplete mandatory FNOL fields

Routing Engine – Determines optimal claim handling path based on business logic

Schema Models – Enforces consistent, validated API responses

This design reflects how claims intelligence systems are typically built in production environments.

📂 Project Structure
cliams_agent/
├── app/
│   ├── main.py        # FastAPI application entry point
│   ├── extractor.py  # FNOL data extraction logic
│   ├── validator.py  # Mandatory field validation
│   ├── router.py     # Claim routing rules
│   ├── models.py     # Response schemas
├── samples/
│   ├── fnol_sample.py
│   └── ACORD_Automobile_FNOL_Sample.pdf
├── requirements.txt

🔄 FNOL Processing Workflow

FNOL PDF is uploaded to the API

Text is extracted from the document

Key FNOL fields are identified

Missing or incomplete mandatory fields are detected

The claim is routed to one of the following workflows:

Fast Track

Manual Review

Investigation

Specialist Review

A structured and explainable JSON response is returned

🤖 AI & Automation Strategy

The system does not require OpenAI or any paid external APIs

A local LLM (via Ollama) can optionally enhance field extraction

If the local LLM is unavailable, the system automatically falls back to rule-based extraction without failure

This approach ensures:

No dependency on external API quotas

Predictable and auditable behavior

Cost-efficient deployment suitable for production use

🚀 Running the Application
Install dependencies
pip install -r requirements.txt

Start the FastAPI server
uvicorn app.main:app --reload

🧪 Sample FNOL Test

A realistic ACORD Automobile Loss Notice PDF is included to demonstrate end-to-end processing.

Run the sample test
python samples/fnol_sample.py


This script uploads the FNOL PDF to the API and prints the processed claim result.

📦 API Endpoint
POST /process-claim

Input

Multipart form-data upload

file: FNOL PDF document

Response

{
  "extractedFields": { ... },
  "missingFields": [ ... ],
  "recommendedRoute": "Manual Review",
  "reasoning": "Mandatory driver information is missing."
}
