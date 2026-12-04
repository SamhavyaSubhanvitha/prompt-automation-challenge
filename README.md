# CritiGuard AI

**AI-powered automation assessment using Python, LangChain and Google Gemini.**

CritiGuard AI helps you explore whether a task is suitable for automation. It evaluates possible benefits, risks, limitations and safeguards through three assessment workflows.

## What can you do with CritiGuard AI?

1. **E-commerce assessment:** Explore automation opportunities for online shopping tasks, such as product recommendations, order tracking and returns.
2. **Medical automation assessment:** Explore the feasibility and risks of medical automation, with qualified clinician review required for any clinical use.
3. **AI vs Quantum Computing comparison:** Compare classical AI and quantum computing for low-, medium- and high-criticality tasks.

## Features

- Three independent assessment workflows.
- Google Gemini integration using LangChain.
- Structured output validation with Pydantic.
- Input validation and basic prompt-injection screening.
- Python-based risk policies.
- Human-approval requirements for sensitive operations.
- API error handling for rate limits, timeouts and service interruptions.
- Markdown and JSON report generation.
- Automated tests using mocked model responses.

## Technology used

- Python
- LangChain
- Google Gemini API
- `langchain-google-genai`
- Pydantic
- pytest
- python-dotenv

## 1. Download the project

Open PowerShell and run:

```powershell
git clone https://github.com/SamhavyaSubhanvitha/prompt-automation-challenge.git
cd prompt-automation-challenge
```

## 2. Set up Python

Create a virtual environment:

```powershell
py -m venv .venv
```

Activate it:

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## 3. Install the required packages

Run:

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Wait for the installation to finish before continuing.

## 4. Configure your Gemini API key

CritiGuard AI uses Google Gemini to generate assessment results.

First, create your environment configuration file:

```powershell
Copy-Item .env.example .env
```

Open it:

```powershell
notepad .env
```

Add your Gemini API key to the `GEMINI_API_KEY` setting. You can also configure the model using `GEMINI_MODEL` if that setting is included in your environment file.

Save the file and close Notepad.

**Important:** Keep your API key private. Do not share your `.env` file or upload it to GitHub.

## 5. Run CritiGuard AI

You can run each assessment separately.

**E-commerce assessment**

```powershell
python run_critiguard.py --task commerce
```

**Medical automation assessment**

```powershell
python run_critiguard.py --task clinical
```

**AI vs Quantum Computing comparison**

```powershell
python run_critiguard.py --task quantum
```

**Run all three assessments**

```powershell
python run_critiguard.py --task all
```

You can also provide your own scenario. For example:

```powershell
python run_critiguard.py --task commerce --query "Assess automation of product recommendations, order tracking and returns."
```

## 6. View your reports

After a successful assessment, generated reports are saved in the `artifacts/` folder.

Each assessment produces:

- **Markdown (`.md`):** A readable assessment report.
- **JSON (`.json`):** Structured assessment data.

You can open Markdown reports using VS Code or Notepad.

## 7. Run the automated tests

To check that the project is working correctly, run:

```powershell
python -m pytest -q
```

The current test suite contains **41 tests** (40 offline tests and 1 live Gemini integration test).

The tests cover:

- Input validation.
- Structured data validation.
- Risk-policy enforcement.
- Workflow execution.
- Gemini gateway configuration.
- Error handling.
- Report generation.
- Repeated workflow execution performance.

The tests use mocked model responses where appropriate, so they do not require live Gemini API calls.

## How the Gemini integration works

The Gemini connection is configured in `engine/gemini_gateway.py`.

The application:

1. Reads the Gemini API key and model configuration from environment variables.
2. Creates a LangChain `ChatGoogleGenerativeAI` client.
3. Connects the model to the assessment workflows.
4. Validates structured model responses.
5. Applies Python-based risk policies.
6. Generates Markdown and JSON reports.

The application also handles common API problems, including rate limits, service unavailability and request timeouts.

## Project structure

```text
critiguard-ai/
â”‚
â”œâ”€â”€ engine/
â”‚   â”œâ”€â”€ __init__.py
â”‚   â”œâ”€â”€ data_contracts.py
â”‚   â”œâ”€â”€ input_guard.py
â”‚   â”œâ”€â”€ gemini_gateway.py
â”‚   â”œâ”€â”€ failure_handlers.py
â”‚   â”œâ”€â”€ risk_policy.py
â”‚   â””â”€â”€ workflow_manager.py
â”‚
â”œâ”€â”€ workflows/
â”‚   â”œâ”€â”€ __init__.py
â”‚   â”œâ”€â”€ commerce_flow.py
â”‚   â”œâ”€â”€ clinical_flow.py
â”‚   â””â”€â”€ quantum_analysis_flow.py
â”‚
â”œâ”€â”€ reporting/
â”‚   â”œâ”€â”€ __init__.py
â”‚   â”œâ”€â”€ report_builder.py
â”‚   â””â”€â”€ report_archive.py
â”‚
â”œâ”€â”€ quality_checks/
â”‚   â”œâ”€â”€ __init__.py
â”‚   â”œâ”€â”€ test_contracts.py
â”‚   â”œâ”€â”€ test_input_guard.py
â”‚   â”œâ”€â”€ test_policy.py
â”‚   â”œâ”€â”€ test_reporting.py
â”‚   â”œâ”€â”€ test_workflows.py
â”‚   â”œâ”€â”€ test_speed.py
â”‚   â”œâ”€â”€ test_gemini_gateway.py
â”‚   â”œâ”€â”€ test_critical_workflows.py
â”‚   â””â”€â”€ test_error_handling.py
â”‚
â”œâ”€â”€ artifacts/
â”œâ”€â”€ run_critiguard.py
â”œâ”€â”€ requirements.txt
â”œâ”€â”€ .env.example
â”œâ”€â”€ .gitignore
â””â”€â”€ README.md
```
## Current project validation

- Three assessment workflows were successfully run during development.
- Markdown and JSON reports were generated.
- Automated test suite: **41 tests passed**, including 1 live Gemini integration test.
- Workflow tests use mocked responses to measure local execution overhead, not live Gemini API response time.

