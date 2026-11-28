# Reusable UI Test Automation Framework (Python · Selenium · Pytest)

A modular, application-agnostic end-to-end UI test automation framework engineered with **Python**, **Selenium 4**, and **Pytest**. Built to scale across different web applications through strict separation of concerns, design patterns, and automated CI/CD reporting.

---

## Software Engineering Principles Applied

| Principle / Pattern | Where & How It Is Applied |
| :--- | :--- |
| **Page Object Model (POM)** | `pages/` models application screens and `pages/components/` models shared UI widgets. |
| **Single Responsibility (SRP)** | Page objects own UI interactions; `tests/` own test intent and assertions; `core/` owns browser lifecycle and waits. |
| **Encapsulation** | Element locators are private (`_LOCATOR`) inside Page Objects; tests call only business-level methods. |
| **DRY** | `core/base_page.py` centralizes explicit waits (`WebDriverWait`) and safe actions; `core/assertions.py` standardizes assertions. |
| **Dependency Injection** | Pytest fixtures in `tests/conftest.py` inject `driver`, `env_config`, and `test_data` directly into tests. |
| **Factory & Strategy Patterns** | `core/browser_factory.py` encapsulates browser/execution strategies (Chrome, Firefox, Headless, Grid) behind a single factory. |

---

## Virtual Environment (`venv`) Setup & Operation

Always isolate dependencies in a dedicated `venv` inside the project root (ignored by `.gitignore`).

### 1. Clone the Repository
```bash
git clone https://github.com/Omarrhussain/Web_UI_Automation_Framework.git
cd Web_UI_Automation
```

### 2. Create & Activate the Virtual Environment

**Linux / macOS:**
```bash
python3 -m venv Web_UI_Automation
source Web_UI_Automation/bin/activate
```

**Windows (PowerShell):**
```powershell
python -m venv venv
.\Web_UI_Automation\Scripts\Activate.ps1
```

**Windows (Command Prompt):**
```cmd
python -m venv venv
Web_UI_Automation\Scripts\activate.bat
```

*(You will see `(Web_UI_Automation)` prefixed in your terminal prompt once active).*

### 3. Install Dependencies
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Deactivate the Virtual Environment
When finished working on the project, exit the virtual environment:
```bash
deactivate
```

---

## Running the Tests

With `(venv)` activated, run tests using `pytest` or the provided `Makefile`:

```bash
# Run the full suite in parallel (configured in pytest.ini)
pytest

# Run smoke tests only in headless Chrome against staging
pytest -m smoke --browser=chrome --env=staging --headless

# Run regression tests in Firefox against dev
pytest -m regression --browser=firefox --env=dev

# Or use Makefile shortcuts (Linux/macOS):
make setup       # Creates venv and installs requirements
make smoke       # Runs headless smoke tests
make regression  # Runs headless regression tests
```

### CLI Options

| Flag | Default | Description |
| :--- | :--- | :--- |
| `--browser` | `chrome` | Target browser (`chrome` or `firefox`) |
| `--env` | `staging` | Environment key in `config/environments.yaml` (`dev`, `staging`, `prod`) |
| `--headless` | `False` | Run browsers without a visible GUI window |
| `--grid-url` | `None` | Optional remote Selenium Grid URL (e.g., `http://localhost:4444/wd/hub`) |

---

## Reports, Logs & Screenshots

* **HTML Report:** Generated at `reports/report.html` (self-contained with embedded screenshots).
* **Failure Screenshots:** Automatically captured on test failure under `reports/screenshots/`.
* **Execution Logs:** Worker-isolated logs stored under `reports/logs/`.

---

## CI/CD Pipeline (GitHub Actions)

1. **Continuous Integration (`.github/workflows/ci.yml`):** Triggered on every Pull Request to `main`. Creates an isolated `venv`, installs dependencies, and executes `@pytest.mark.smoke` in headless Chrome.
2. **Continuous Deployment (`.github/workflows/cd.yml`):** Triggered on pushes to `main` or manual dispatch (`workflow_dispatch`). Executes parallel cross-browser regression (`chrome` and `firefox`) and deploys the HTML reports to **GitHub Pages** *(enable in Repo Settings → Pages → Source: GitHub Actions)*.

---

## License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.
