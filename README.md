# playwright-ci-allure

[![tests](https://github.com/aditya4731/playwright-ci-allure/actions/workflows/tests.yml/badge.svg)](https://github.com/aditya4731/playwright-ci-allure/actions) ![License: MIT](https://img.shields.io/badge/license-MIT-blue) [![Allure report](https://img.shields.io/badge/Allure-report-FF6F00)](https://aditya4731.github.io/playwright-ci-allure/)

UI test suite for [SauceDemo](https://www.saucedemo.com) using Python, pytest-playwright and Allure, wired to a GitHub Actions pipeline.

## Features
- Page object (`pages/login_page.py`) and reusable fixtures (`login_page`, `logged_in`)
- 10 tests: login (4), inventory (3), cart and checkout (3)
- On failure: full-page screenshot (saved to `screenshots/` and attached to Allure) and a Playwright trace (`test-results/`)
- CI: runs on push and PR, browser matrix, artifacts for Allure results, traces and screenshots, optional Allure report on GitHub Pages

## Run locally
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
playwright install chromium
pytest                # headless
pytest --headed       # watch it run
```

## Allure report
```bash
allure serve allure-results   # requires the Allure CLI
```

## Open a failure trace
```bash
playwright show-trace test-results/<test-folder>/trace.zip
```

## CI
Workflow: `.github/workflows/tests.yml`

1. The matrix job installs dependencies and the browser, then runs pytest.
2. It uploads `allure-results-*` and `traces-*` artifacts (also on failure).
3. On pushes to `main`, the `report` job builds the Allure report and deploys it to GitHub Pages. Enable Pages with source "GitHub Actions" first.

## Layout
```
conftest.py   fixtures and failure screenshot hook
pages/        page objects
tests/        test modules
pytest.ini    options, base_url, Allure output
```
