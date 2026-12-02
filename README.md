# CritiGuard AI

**An AI-powered automation feasibility and risk assessment prototype built with Python, LangChain and Google Gemini.**

CritiGuard AI evaluates whether automation is appropriate for tasks with different levels of criticality. It combines Gemini-generated structured assessments with deterministic Python risk policies to identify risks, safeguards and human-approval requirements.

## Project objectives

CritiGuard AI demonstrates three assessment workflows:

1. **E-commerce automation - Medium criticality:** Evaluates automation opportunities, benefits, limitations, risks and safeguards.
2. **Medical automation - High criticality:** Evaluates feasibility and safety while requiring qualified human oversight for clinical use.
3. **AI vs Quantum Computing:** Compares classical AI and quantum computing across low-, medium- and high-criticality tasks.

## Key features

- Three independent assessment workflows.
- LangChain Expression Language (LCEL) pipelines.
- Google Gemini API integration through `ChatGoogleGenerativeAI`.
- Pydantic-based structured output validation.
- Input validation and basic prompt-injection screening.
- Deterministic Python risk-policy enforcement.
- Human-approval requirements for sensitive decisions.
- Friendly handling of API errors, including rate limits, service unavailability and timeouts.
- Reduced exposure of sensitive exception details in application logs and user-facing errors.
- Markdown and JSON report generation.
- Automated tests using mocked model responses.
- Workflow execution and repeated-run performance checks.

## Technology stack

- Python
- LangChain
- langchain-google-genai
- Google Gemini API
- Pydantic
- pytest
- python-dotenv

## Project structure

```text
critiguard-ai/
|-- engine/
|   |-- __init__.py
|   |-- data_contracts.py
|   |-- input_guard.py
|   |-- gemini_gateway.py
|   |-- failure_handlers.py
|   |-- risk_policy.py
|   |-- workflow_manager.py
|-- workflows/
|   |-- __init__.py
|   |-- commerce_flow.py
|   |-- clinical_flow.py
|   |-- quantum_analysis_flow.py
|-- reporting/
|   |-- __init__.py
|   |-- report_builder.py
|   |-- report_archive.py
|-- quality_checks/
|   |-- __init__.py
|   |-- test_contracts.py
|   |-- test_input_guard.py
|   |-- test_policy.py
|   |-- test_reporting.py
|   |-- test_workflows.py
|   |-- test_speed.py
|   |-- test_gemini_gateway.py
|   |-- test_critical_workflows.py
|   |-- test_error_handling.py
|-- artifacts/
|-- run_critiguard.py
|-- requirements.txt
|-- .env.example
|-- .gitignore
|-- README.md
```

## Setup - Windows PowerShell

### 1. Clone the repository

```powershell
git clone https://github.com/SamhavyaSubhanvitha/prompt-automation-challenge.git
cd prompt-automation-challenge
```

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
python -m pip install -r requirements.txt
```

### 4. Configure the Gemini API key

```powershell
Copy-Item .env.example .env
notepad .env
```

Add your Gemini API key to the `GEMINI_API_KEY` setting and save the file.

The optional `GEMINI_MODEL` setting controls which Gemini model is used.

**Security:** Never commit `.env`, publish your API key, or include credentials in screenshots or demonstration videos.

### 5. Run an assessment

Run individual workflows:

```powershell
python run_critiguard.py --task commerce
python run_critiguard.py --task clinical
python run_critiguard.py --task quantum
```

Run all three workflows:

```powershell
python run_critiguard.py --task all
```

You can also supply a custom scenario:

```powershell
python run_critiguard.py --task commerce --query "Assess automation of product recommendations, order tracking and returns."
```

### 6. Run automated tests

```powershell
python -m pytest -q
```

The current development test suite has **25 passing tests**.

The tests use mocked model responses and injected LangChain runnable chains where appropriate. They do not require live Gemini API requests.

## Gemini integration and error handling

The Gemini gateway is implemented in `engine/gemini_gateway.py`.

It:

- Reads the API key and model configuration from environment variables.
- Creates a LangChain `ChatGoogleGenerativeAI` client.
- Configures a request timeout and retry allowance.
- Supplies the model to workflow chains that invoke the actual API.

The workflow manager handles common service failures, including HTTP 503, HTTP 429, HTTP 504 and timeouts. Unexpected errors are reported using safer user-facing messages without logging raw exception details.

## Risk policies

CritiGuard AI applies deterministic policy metadata after structured model output is validated.

- **Clinical:** High criticality, high risk band and mandatory qualified clinician review.
- **Commerce:** Medium criticality with human approval for sensitive operations.
- **Quantum:** Experimental technology assessment with human oversight and evidence-based technology selection.

These policies are application-level safeguards, not proof that a system is safe for production use.

## Reports

Generated assessments are saved in the `artifacts/` directory in two formats:

- Markdown (`.md`) for readable reports.
- JSON (`.json`) for structured data and further processing.

Generated report files are excluded from Git by default.

## Testing and performance validation

The automated suite covers:

- Pydantic data-contract validation.
- Input validation and basic prompt-injection screening.
- Deterministic risk-policy enforcement.
- Commerce workflow execution.
- Clinical and quantum workflow execution.
- Markdown reporting.
- Gemini gateway configuration and missing settings.
- Invalid model output and API error handling.
- Protection against exposing sensitive exception details.
- Repeated mocked workflow execution performance.

**Performance limitation:** The performance tests measure local workflow overhead using mocked responses. They do not measure live Gemini API latency, network performance or production throughput.

## Safety, limitations and responsible use

- The clinical workflow is an informational feasibility and safety assessment, not a medical device or clinically validated system.
- It must not autonomously diagnose, prescribe, triage or make treatment decisions.
- Qualified clinicians must review any output before possible clinical use.
- Emergency symptoms must be escalated through established emergency pathways.
- Do not enter patient identifiers, personal medical records, credentials or other sensitive information.
- Input screening is a basic defence, not a complete security boundary.
- Generated reports are drafts and require human review.
- The deterministic risk policy adds application-level guardrails but does not certify the safety of an automated system.
- Model-generated assessments may contain inaccurate or incomplete information.

## Current validation

- Three assessment workflows successfully generated Markdown and JSON reports during development.
- Automated test suite: **25 tests passed**.
- Gemini gateway configuration and error-handling tests use mocked clients.
- Workflow tests use injected runnable chains to avoid unnecessary external API calls.

## Future improvements

- Live Gemini integration testing in a controlled environment.
- More comprehensive retry and API failure management.
- Expanded input-security and prompt-injection testing.
- Real API latency measurements and benchmarking.
- Improved report visualizations.
- Expanded policy configuration and audit logging.

## Project disclaimer

CritiGuard AI is an independently developed hackathon prototype intended to demonstrate automation feasibility assessment and responsible AI design. It is not a production safety certification system or a substitute for qualified professional judgment.
