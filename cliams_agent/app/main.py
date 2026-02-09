from fastapi import FastAPI, UploadFile, File
import shutil
import tempfile
import os

from app.extractor import extract_text_from_pdf, extract_fields
from app.validator import find_missing_fields
from app.router import route_claim
from app.models import ClientResult

app = FastAPI(title="Autonomous Claims Processing Agent")


@app.post("/process-claim", response_model=ClientResult)
async def process_claim(file: UploadFile = File(...)):
    # Explicit Windows-safe temp directory
    temp_dir = tempfile.gettempdir()
    os.makedirs(temp_dir, exist_ok=True)

    temp_file_path = os.path.join(temp_dir, file.filename)

    with open(temp_file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    try:
        text = extract_text_from_pdf(temp_file_path)
        extracted_fields = extract_fields(text)
        missing_fields = find_missing_fields(extracted_fields)

        route, reason = route_claim(extracted_fields, missing_fields)

        return ClientResult(
            extractedFields=extracted_fields,
            missingFields=missing_fields,
            recommendedRoute=route,
            reasoning=reason,
        )
    finally:
        if os.path.exists(temp_file_path):
            os.remove(temp_file_path)
