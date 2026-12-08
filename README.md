# job-feed-starter (practice repo for a hiring task)

A small Python job feed. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed.
Run the tests: `pip install pytest && pytest -q`. Three tests fail today. See `ISSUE.md`.

## Backend API

Run the API from the repository root:

```bash
python app.py
```

Then open `http://127.0.0.1:8000/jobs`. Filter with, for example,
`http://127.0.0.1:8000/jobs?city=Pune&q=analyst`. The fresher-only filter is on
by default; add `fresher_only=false` to include all experience levels.

Run tests with:

```bash
python -m pip install pytest
python -m pytest -q
```
