# FakeStoreAPI Test Suite

A clean API automation framework for [FakeStoreAPI](https://fakestoreapi.com/) built with Python, Requests, Pytest, schema validation, data-driven tests, and GitHub Actions CI.

## What this project covers

- Cart CRUD: `POST`, `GET`, `PUT`, `DELETE`
- Positive and negative API scenarios
- Authentication
- Response schema validation
- Data-driven test for 3+ product IDs
- Contract/snapshot-style response shape validation
- HTML reporting
- Parallel execution

## Tech Stack

- Python 3.12+
- Pytest
- Requests
- jsonschema
- pytest-html
- pytest-xdist
- GitHub Actions

## Project Structure

```text
.
├── tests/
├── utils/
├── snapshots/
├── .github/workflows/
├── conftest.py
├── pytest.ini
├── requirements.txt
└── README.md
```

## Setup

```bash
git clone <your-repo-url>
cd <your-repo-folder>
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## Run tests

```bash
pytest
```

## Run in parallel

```bash
pytest -n auto
```

## Run only API tests

```bash
pytest -m api
```

## Reports

HTML report is generated at:

```text
reports/html/report.html
```

The folder is created automatically before test execution.

## GitHub Actions

The workflow runs on push to `main`, on pull requests, and on manual trigger.

## Notes

- `requirements.txt` is the dependency file to commit.
- `requirement.txt` from the earlier draft should be deleted.
- Valid auth credentials are sourced from the public FakeStoreAPI user set.

## Future scope

- Additional schema snapshots
- More negative edge cases
- Contract tests for products
- Rate-limit and timeout checks
