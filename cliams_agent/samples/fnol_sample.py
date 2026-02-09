import requests

API_URL = "http://127.0.0.1:8000/process-claim"
PDF_PATH = "fnol_fraud_keyword.pdf"


def test_fnol_upload():
    """
    Sample FNOL test script.
    Uploads a FNOL PDF and prints the processed claim result.
    """

    with open(PDF_PATH, "rb") as pdf_file:
        files = {"file": pdf_file}
        response = requests.post(API_URL, files=files)

    print("Status Code:", response.status_code)
    print("Response JSON:")
    print(response.json())


if __name__ == "__main__":
    test_fnol_upload()
