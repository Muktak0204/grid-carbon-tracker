# Grid Carbon Tracker

Grid Carbon Tracker collects Great Britain's electricity carbon intensity data from the Carbon Intensity API and serves it through a tested API.

## Running the application

Activate the virtual environment, then run:

```bash
uvicorn app.main:app --reload
```

The API will be available at http://127.0.0.1:8000.

## Running tests

```bash
python -m pytest
```

## Data attribution

Carbon Intensity API, National Energy System Operator (NESO), licensed under CC BY 4.0.