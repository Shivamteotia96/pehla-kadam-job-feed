# Pehla Kadam — Fresher Job Feed

A small Python fresher-job feed with a JSON search API and an optional mobile-first page. The supplied job data is fictional, as stated in the hiring task.

## Run locally

```bash
python app.py
```

Open `http://127.0.0.1:8000/` for the page or `http://127.0.0.1:8000/jobs` for the JSON API.

## Search API

- `GET /jobs` — fresher-friendly jobs, newest first.
- `GET /jobs?city=Pune&q=analyst` — filter by city and job-title substring.
- `GET /jobs?fresher_only=false` — include all experience levels.

The page calls the same `/jobs` endpoint. Apply links open the job URL in the supplied dataset; the project does not collect or forward application forms.

## Tests

```bash
python -m pip install pytest
python -m pytest -q
```

No runtime dependencies are required. The page uses plain HTML, CSS, and JavaScript.
