# Function to read a Google doc file
# Input URL example: https://docs.google.com/document/d/e/2PACX-1vTMOmshQe8YvaRXi6gEPKKlsC6UpFJSMAk4mQjLm_u1gmHdVVTaeh7nBNFBRlui0sTZ-snGwZM4DBCT/pub
import re

from googleapiclient.discovery import build


DOCS_SCOPE = "https://www.googleapis.com/auth/documents.readonly"


def read_google_doc(url: str, credentials) -> str:
    match = re.search(r"/document/d/([a-zA-Z0-9_-]+)", url)
    if not match:
        raise ValueError("Could not find a Google Docs document ID in the URL")

    service = build("docs", "v1", credentials=credentials)
    document = service.documents().get(documentId=match.group(1)).execute()

    def extract(content: list[dict]) -> str:
        parts = []

        for item in content:
            if "paragraph" in item:
                parts.append("".join(
                    element.get("textRun", {}).get("content", "")
                    for element in item["paragraph"].get("elements", [])
                ))
            elif "table" in item:
                rows = []
                for row in item["table"].get("tableRows", []):
                    cells = [
                        extract(cell.get("content", [])).strip()
                        for cell in row.get("tableCells", [])
                    ]
                    rows.append("\t".join(cells))
                parts.append("\n".join(rows) + "\n")
            elif "tableOfContents" in item:
                parts.append(extract(item["tableOfContents"].get("content", [])))

        return "".join(parts)

    return extract(document.get("body", {}).get("content", []))


import re
import requests


def read_public_google_doc(url: str) -> str:
    match = re.search(r"/document/d/([a-zA-Z0-9_-]+)", url)
    if not match:
        raise ValueError("Could not find a Google Docs document ID in the URL")

    export_url = (
        f"https://docs.google.com/document/d/{match.group(1)}/export?format=txt"
    )
    response = requests.get(export_url, timeout=30)
    response.raise_for_status()
    return response.text

import argparse

def main() -> None:
    parser = argparse.ArgumentParser(description="Read a public Google Doc")
    parser.add_argument("url", help="URL of the Google Doc")
    args = parser.parse_args()

    try:
        print(read_public_google_doc(args.url))
    except (ValueError, requests.RequestException) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()