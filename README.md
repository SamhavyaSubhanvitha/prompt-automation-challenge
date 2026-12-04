# CritiGuard AI

**AI-powered automation assessment using Python, LangChain and Google Gemini.**

CritiGuard AI helps evaluate whether tasks are suitable for automation. It assesses potential benefits, risks, limitations and safeguards through three independent workflows.

## What can you do with CritiGuard AI?

1. **E-commerce assessment:** Explore automation opportunities for online shopping tasks, including product recommendations, order tracking and returns.
2. **Medical automation assessment:** Evaluate the feasibility, benefits and risks of medical automation. Clinical decisions require qualified human oversight.
3. **AI vs Quantum Computing comparison:** Compare classical AI and quantum computing across low-, medium- and high-criticality tasks, with real-world industry examples.

## Features

- Three independent assessment workflows.
- Google Gemini integration through LangChain.
- Structured model outputs validated with Pydantic.
- Input validation and prompt-injection screening.
- Explicit Python-based risk policies.
- Human-approval requirements for sensitive operations.
- Error handling for API rate limits, timeouts and service interruptions.
- Independent workflow execution so one failure does not automatically stop other selected workflows.
- Markdown and JSON report generation.
- Automated tests using mocked model responses.

## Technology stack

- Python
- LangChain
- Google Gemini API
- `langchain-google-genai`
- Pydantic
- pytest
- python-dotenv

## Project architecture

CritiGuard AI separates model communication, workflow logic, risk decisions and report generation.

| Component | Responsibility |
|---|---|
| `engine/` | Shared application logic, input checks, model access, data contracts, error handling and risk policies |
| `workflows/` | Independent e-commerce, clinical and quantum-comparison workflows |
| `reporting/` | Markdown and JSON report creation and archiving |
| `quality_checks/` | Automated tests for contracts, policies, workflows, reporting and error handling |
| `artifacts/` | Generated assessment reports |

### Main components

- **`data_contracts.py`:** Defines Pydantic models that validate structured assessment results. Quantum results require exactly three criticality tiers, five AI comparison points, five quantum comparison points and four industry case studies.
- **`input_guard.py`:** Checks user input and screens for potentially unsafe prompt instructions.
- **`gemini_gateway.py`:** Configures the Google Gemini model connection through LangChain.
- **`failure_handlers.py`:** Provides shared handling for expected application and model failures.
- **`risk_policy.py`:** Applies task-specific risk classifications and oversight requirements.
- **`workflow_manager.py`:** Coordinates workflow execution and handles model or workflow errors.
- **`quantum_analysis_flow.py`:** Builds the AI-versus-quantum comparison and formats the results as Markdown.

## Quantum computing comparison

The quantum workflow compares classical AI and quantum computing without assuming that quantum systems are automatically faster or better.

It includes four required industry areas:

1. **Drug discovery:** Molecular modelling and computational chemistry.
2. **Logistics:** Routing, scheduling and optimization problems.
3. **Finance:** Portfolio optimization and related computational problems.
4. **Manufacturing:** Production planning and job-shop scheduling.

Each case study describes:
- The real-world problem.
- The classical AI approach.
- The potential quantum or hybrid approach.
- The maturity of the technology.
- Current limitations and practical considerations.

The workflow also distinguishes experimental research from established production use. Quantum computing results should not be interpreted as proof of practical advantage over classical systems.

## Installation

### 1. Download the project

Open PowerShell and run:

```powershell
git clone https://github.com/SamhavyaSubhanvitha/prompt-automation-challenge.git
cd prompt-automation-challenge
```

### 2. Create and activate a virtual environment

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 4. Configure Gemini

Create your local environment file:

```powershell
Copy-Item .env.example .env
notepad .env
```

Set your Gemini API key in the `GEMINI_API_KEY` setting. Configure `GEMINI_MODEL` if supported by your environment template.

Save the file and close Notepad.

**Security:** Never commit or share `.env`. Keep API credentials private. The repository's `.gitignore` excludes the local environment file.

## Run CritiGuard AI

Use the following commands from the project directory.

### E-commerce assessment

```powershell
python run_critiguard.py --task commerce
```

### Medical automation assessment

```powershell
python run_critiguard.py --task clinical
```

### AI vs Quantum Computing comparison

```powershell
python run_critiguard.py --task quantum
```

### Run all three workflows

```powershell
python run_critiguard.py --task all
```

### Provide a custom scenario

```powershell
python run_critiguard.py --task commerce --query "Assess automation of product recommendations, order tracking and returns."
```

For a detailed quantum comparison:

```powershell
python run_critiguard.py --task quantum --query "Compare classical AI and quantum computing for drug discovery, logistics, financial portfolio optimization, and manufacturing scheduling. Include four real-world case studies, technology maturity, limitations, criticality tiers, and human oversight."
```

To see all available command-line options:

```powershell
python run_critiguard.py --help
```

## Reports

Successful assessments generate reports in the `artifacts/` directory.

Each assessment produces:

- **Markdown (`.md`):** A readable report.
- **JSON (`.json`):** Structured assessment results.

Markdown reports can be opened using VS Code or Notepad.

## Error handling and safety

CritiGuard AI uses multiple safeguards:

- Input checks help reject unsuitable or potentially unsafe instructions.
- Pydantic contracts validate model output before it is used.
- Explicit risk policies prevent unknown task types from silently receiving an unrelated policy.
- Sensitive clinical workflows require human oversight.
- Expected application errors are handled separately from unexpected model-provider failures.
- Common Gemini service problems, including rate limits, timeouts and temporary service unavailability, receive controlled error handling.
- When multiple workflows are selected, an individual workflow failure is reported without automatically preventing the remaining workflows from running.

AI-generated assessments are decision-support material, not a substitute for professional medical, legal, financial or other expert advice.

## Testing

Run the default offline test suite:

```powershell
python -m pytest -q
```

**Latest local result:** 46 passed, 1 deselected.

The deselected test is the live Gemini integration test. The default suite uses mocked model responses where appropriate and does not require a live Gemini request.

Tests cover:

- Input validation and prompt-injection screening.
- Pydantic data contracts.
- Required quantum criticality tiers and industry case studies.
- Risk-policy enforcement, including unknown task handling.
- Independent workflow execution.
- Gemini gateway behavior.
- Error handling.
- Markdown and JSON reporting.
- Report archiving.
- CLI behavior.
- Local workflow execution overhead.

### Run the live Gemini integration test

The integration test contacts the configured Gemini service. To run it separately:

```powershell
$env:RUN_GEMINI_INTEGRATION = "1"
python -m pytest -v -s -m integration
Remove-Item Env:RUN_GEMINI_INTEGRATION -ErrorAction SilentlyContinue
```

Live API tests depend on external service availability and may take longer than offline tests.

### Performance measurement

The local performance tests measure workflow execution overhead using controlled or mocked responses. They do not represent end-to-end Gemini API latency, which also depends on network conditions and provider response time.

## Continuous integration

The repository includes a GitHub Actions workflow at:

```text
.github/workflows/tests.yml
```

It installs the Python dependencies and runs the offline test suite on pushes and pull requests targeting `main`. Live Gemini integration tests are excluded from CI so that the automated checks do not require a private API credential.

## Project structure

```text
critiguard-ai/
+-- engine/
¦   +-- __init__.py
¦   +-- data_contracts.py
¦   +-- input_guard.py
¦   +-- gemini_gateway.py
¦   +-- failure_handlers.py
¦   +-- risk_policy.py
¦   +-- workflow_manager.py
+-- workflows/
¦   +-- __init__.py
¦   +-- commerce_flow.py
¦   +-- clinical_flow.py
¦   +-- quantum_analysis_flow.py
+-- reporting/
¦   +-- __init__.py
¦   +-- report_builder.py
¦   +-- report_archive.py
+-- quality_checks/
¦   +-- __init__.py
¦   +-- test_contracts.py
¦   +-- test_input_guard.py
¦   +-- test_policy.py
¦   +-- test_reporting.py
¦   +-- test_workflows.py
¦   +-- test_speed.py
¦   +-- test_gemini_gateway.py
¦   +-- test_critical_workflows.py
¦   +-- test_error_handling.py
¦   +-- test_gemini_live.py
¦   +-- test_independent_workflows.py
¦   +-- test_risk_policy_unknown_task.py
¦   +-- test_report_archive_extra.py
¦   +-- test_cli.py
+-- artifacts/
+-- .github/
¦   +-- workflows/
¦       +-- tests.yml
+-- run_critiguard.py
+-- requirements.txt
+-- pytest.ini
+-- .env.example
+-- .gitignore
+-- README.md
```

## Current validation

- All three assessment workflows have been exercised during development.
- The quantum workflow successfully generated a report containing four industry case studies.
- Markdown and JSON report generation has been verified.
- Latest default offline test result: **46 passed, 1 deselected**.
- A live Gemini quantum assessment completed successfully during development.
- GitHub Actions previously completed successfully for the committed version.

---

**CritiGuard AI — Responsible automation assessment with structured AI workflows and human oversight.**
