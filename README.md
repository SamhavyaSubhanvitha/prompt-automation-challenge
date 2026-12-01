# CritiGuard AI

**An AI-powered automation feasibility and risk assessment prototype built with Python, LangChain and Google Gemini.**

CritiGuard AI evaluates whether automation is appropriate for tasks with different levels of criticality. It combines Gemini-generated assessments with deterministic Python risk policies to highlight risks, safeguards and human-approval requirements.

## Project objectives

CritiGuard AI demonstrates three assessment workflows:

1. **E-commerce automation — Medium criticality:** Evaluates automation opportunities, benefits, limitations, risks and safeguards.
2. **Medical automation — High criticality:** Evaluates feasibility and safety while requiring qualified human oversight for clinical use.
3. **AI vs Quantum Computing:** Compares the suitability, limitations and potential applications of classical AI and quantum computing across low-, medium- and high-criticality tasks.

## Key features

- Three independent assessment workflows.
- LangChain Expression Language (LCEL) pipelines.
- Google Gemini integration.
- Pydantic-based structured output validation.
- Input validation and basic prompt-injection screening.
- Deterministic Python risk-policy enforcement.
- Human-approval requirements for sensitive decisions.
- Application-level error handling for API failures.
- Markdown and JSON report generation.
- Automated tests using mocked model responses.

## Technology stack

- Python
- LangChain
- Google Gemini API
- Pydantic
- pytest
- python-dotenv

## Project structure

```text
critiguard-ai/
├── engine/
│   ├── data_contracts.py
│   ├── input_guard.py
│   ├── gemini_gateway.py
│   ├── failure_handlers.py
│   ├── risk_policy.py
│   └── workflow_manager.py
├── workflows/
│   ├── commerce_flow.py
│   ├── clinical_flow.py
│   └── quantum_analysis_flow.py
├── reporting/
│   ├── report_builder.py
│   └── report_archive.py
├── quality_checks/
├── artifacts/
├── run_critiguard.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Setup — Windows PowerShell

### 1. Clone or download the project

Open PowerShell in the project folder.

### 2. Create and activate a virtual environment

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation for the current session:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Configure the Gemini API key

```powershell
Copy-Item .env.example .env
notepad .env
```

Add your Gemini API key to the `GEMINI_API_KEY` setting and save the file.

**Security:** Never commit `.env` or publish your API key.

### 5. Run an assessment

```powershell
python run_critiguard.py --task commerce
python run_critiguard.py --task clinical
python run_critiguard.py --task quantum
```

To run all three workflows:

```powershell
python run_critiguard.py --task all
```

### 6. Run automated tests

```powershell
pytest -q
```

The project's automated tests use mocked model responses and do not require a live Gemini API request.

## Example with a custom scenario

```powershell
python run_critiguard.py --task commerce --query "Assess automation of product recommendations, order tracking and returns."
```

## Reports

Generated assessments are saved in the `artifacts/` directory in two formats:

- Markdown (`.md`) for readable reports.
- JSON (`.json`) for structured data and further processing.

## Safety, limitations and responsible use

- The clinical workflow is an informational feasibility and safety assessment, not a medical device or clinically validated system.
- It must not autonomously diagnose, prescribe, triage or make treatment decisions.
- Qualified clinicians must review any output before possible clinical use.
- Emergency symptoms must be escalated through established emergency pathways.
- Do not enter patient identifiers, personal medical records, credentials or other sensitive information.
- Input screening is a basic defence, not a complete security boundary.
- Generated reports are drafts and require human review.
- The deterministic risk policy adds application-level guardrails but does not certify the safety of an automated system.

## Current validation

The three workflows have successfully generated Markdown and JSON reports during development.

Automated test suite: **12 tests passed**.

## Future improvements

- More comprehensive retry and API failure management.
- Additional input-security and prompt-injection tests.
- More detailed evaluation metrics and benchmarking.
- Improved report visualizations.
- Expanded policy configuration and audit logging.

## Project disclaimer

CritiGuard AI is a hackathon prototype intended to demonstrate automation feasibility assessment and responsible AI design. It is not a production safety certification system.
