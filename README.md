# cicd-practice

A tiny bill splitter to practice CI/CD with GitHub Actions.

- `backend/split.py`: the logic (split a bill in whole cents)
- `tests/`: pytest tests for it
- `frontend/index.html`: the web page
- `.github/workflows/ci.yml`: **CI**, runs the tests on every pull request
- `.github/workflows/cd.yml`: **CD**, on every push to main, tests again, then publishes `frontend/` to GitHub Pages

Run the tests locally: `pip install -r requirements-dev.txt && pytest -v`
