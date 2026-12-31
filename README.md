# AI Invoice Reader
Upload a PDF invoice. Gemini extracts the details, the app checks the total and saves it in SQLite.

## Tech
Python, FastAPI, Gemini API, Pydantic, SQLite, pytest

## Run
Go to the my-invoice-ai folder, then:

    py -m pip install -r requirements.txt
    $env:GEMINI_API_KEY="your_key"
    py -m uvicorn app:app --reload

Open http://127.0.0.1:8000/docs

## Tested
- 4 automated tests pass
- Valid PDF: 200
- Word file: 400
- Duplicate invoice: 409

Built as a learning project with help from Claude (AI).
