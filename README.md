# Survey Response Analyser

Likert means, NPS, segment breakdowns and keyword themes from mock survey responses.

Part of Prat's research/data agent series (batch A4, 2026-12-30). Mock LLM/corpus
by default: everything runs offline with the Python standard library only.
Outward actions (alerts, publishing) are approval-gated where present, and
every run emits an `audit` trail in its output.

## Run

```bash
python3 main.py --demo
python3 -m unittest discover -s tests -v
```

## Sample output (real run, 2026-12-30)

```
{
  "n": 5,
  "likert_mean": 3.8,
  "nps": 0,
  "themes": {
    "battery": 2,
    "app": 2,
    "price": 2,
    "support": 1
  },
  "segments": {
    "pro": 4,
    "student": 3.67
  },
  "audit": [
    "mock responses",
    "theme = keyword presence per response"
  ]
}
```

## Files

- `survey_response_analyser.py` — core logic
- `main.py` — CLI
- `sample_responses.json` — sample input
- `tests/test_survey_response_analyser.py` — unit tests (7 passing)
- `REPORT.md` — build report
