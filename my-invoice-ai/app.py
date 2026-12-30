from fastapi import FastAPI, HTTPException, UploadFile

import etl
from extractor import extract

app = FastAPI(title="AI Invoice Reader")


@app.post("/invoices")
def add_invoice(file: UploadFile):
    pdf = file.file.read()
    if not pdf.startswith(b"%PDF"):
        raise HTTPException(400, "Only PDF files are allowed")
    try:
        invoice = extract(pdf)
    except Exception as e:
        raise HTTPException(502, f"AI extraction failed: {e}")
    data = etl.transform(invoice.model_dump())
    if not etl.load(data):
        raise HTTPException(409, "Duplicate invoice")
    return data


@app.get("/invoices")
def list_invoices():
    return etl.all_rows()