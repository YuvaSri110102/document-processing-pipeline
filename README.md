Claim Processing Pipeline (LangGraph + FastAPI)

Overview

This project implements a multi-agent AI-powered claim processing pipeline using:

FastAPI
LangGraph
Gemini LLM

The system processes uploaded claim PDFs and extracts structured medical and billing information.

Architecture

START
   ↓
Segregator Agent (AI)
   ↓
ID Agent
Discharge Agent
Itemized Bill Agent
   ↓
Aggregator
   ↓
END


Segregator Agent

Classifies each page into 9 document types
Routes only relevant pages to extraction agents

Extraction Agents

Each agent processes only assigned pages:
ID Agent → Identity details
Discharge Agent → Medical discharge details
Itemized Agent → Billing tables and totals
Each agent validates output using Pydantic schemas.

Aggregator

Combines structured outputs into final claim JSON.


Tech Stack

FastAPI
LangGraph
Gemini API
Pydantic
PyMuPDF


API Usage
POST /api/process

Form Data:

claim_id (string)
file (PDF)

Response:

{
  "claim_id": "...",
  "identity": {...},
  "discharge_summary": {...},
  "itemized_bill": {...}
}


Docker

docker build -t claim-pipeline .
docker run -p 8000:8000 --env-file .env claim-pipeline


Key Design Principles

Page-level routing
Multi-agent separation of concerns
Deterministic schema validation
Safe state updates in LangGraph
Clean modular architecture