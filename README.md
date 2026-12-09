# Pehla Kadam — Fresher Job Feed

A mobile-first job discovery page and a small Python JSON API, built with the Python standard library.

## Run locally

```bash
python app.py
```

Open `http://127.0.0.1:8000/` for the website or `http://127.0.0.1:8000/jobs` for the JSON API.

## Search API

- `GET /jobs` — fresher-friendly jobs, newest first.
- `GET /jobs?city=Pune&q=analyst` — filter by city and job title.
- `GET /jobs?fresher_only=false` — include all experience levels.

The frontend calls this same API and renders the job cards. Apply links open the job URL in a new tab.

## Tests

```bash
python -m pip install pytest
python -m pytest -q
```

No runtime dependencies are required.
