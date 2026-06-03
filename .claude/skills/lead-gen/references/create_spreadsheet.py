#!/usr/bin/env python3
"""
Export a leads CSV to a new Google Sheet.

Usage:
    python3 create_spreadsheet.py --input=leads-final.csv --title="Campaign Name — 2026-06-03"

Requirements:
    pip install google-auth google-auth-oauthlib google-api-python-client

Auth setup (one-time):
    1. Go to console.cloud.google.com → New project
    2. Enable Google Sheets API and Google Drive API
    3. Create OAuth 2.0 credentials (Desktop app) → download as credentials.json
    4. Place credentials.json in the same directory as this script
    5. First run will open a browser for authorization → saves token.json for future runs
"""

import argparse
import csv
import json
import os
import sys
from pathlib import Path

try:
    from google.auth.transport.requests import Request
    from google.oauth2.credentials import Credentials
    from google_auth_oauthlib.flow import InstalledAppFlow
    from googleapiclient.discovery import build
    from googleapiclient.errors import HttpError
except ImportError:
    print("Missing dependencies. Run: pip install google-auth google-auth-oauthlib google-api-python-client")
    sys.exit(1)

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive.file",
]

SCRIPT_DIR = Path(__file__).parent
CREDENTIALS_FILE = SCRIPT_DIR / "credentials.json"
TOKEN_FILE = SCRIPT_DIR / "token.json"


def get_credentials():
    creds = None
    if TOKEN_FILE.exists():
        creds = Credentials.from_authorized_user_file(str(TOKEN_FILE), SCOPES)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            if not CREDENTIALS_FILE.exists():
                print(f"credentials.json not found at {CREDENTIALS_FILE}")
                print("See script docstring for setup instructions.")
                sys.exit(1)
            flow = InstalledAppFlow.from_client_secrets_file(str(CREDENTIALS_FILE), SCOPES)
            creds = flow.run_local_server(port=0)
        TOKEN_FILE.write_text(creds.to_json())
    return creds


def read_csv(path: str) -> tuple[list[str], list[list[str]]]:
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        rows = list(reader)
    if not rows:
        print(f"CSV is empty: {path}")
        sys.exit(1)
    return rows[0], rows[1:]


def create_sheet(service, title: str) -> str:
    spreadsheet = service.spreadsheets().create(
        body={
            "properties": {"title": title},
            "sheets": [{"properties": {"title": "Leads"}}],
        },
        fields="spreadsheetId",
    ).execute()
    return spreadsheet["spreadsheetId"]


def write_data(service, spreadsheet_id: str, headers: list[str], rows: list[list[str]]):
    values = [headers] + rows
    service.spreadsheets().values().update(
        spreadsheetId=spreadsheet_id,
        range="Leads!A1",
        valueInputOption="RAW",
        body={"values": values},
    ).execute()


def format_header_row(service, spreadsheet_id: str, col_count: int):
    sheet_id = 0  # "Leads" is the first sheet
    service.spreadsheets().batchUpdate(
        spreadsheetId=spreadsheet_id,
        body={
            "requests": [
                {
                    "repeatCell": {
                        "range": {
                            "sheetId": sheet_id,
                            "startRowIndex": 0,
                            "endRowIndex": 1,
                            "startColumnIndex": 0,
                            "endColumnIndex": col_count,
                        },
                        "cell": {
                            "userEnteredFormat": {
                                "backgroundColor": {"red": 0.2, "green": 0.2, "blue": 0.2},
                                "textFormat": {
                                    "foregroundColor": {"red": 1, "green": 1, "blue": 1},
                                    "bold": True,
                                },
                            }
                        },
                        "fields": "userEnteredFormat(backgroundColor,textFormat)",
                    }
                },
                {
                    "updateSheetProperties": {
                        "properties": {
                            "sheetId": sheet_id,
                            "gridProperties": {"frozenRowCount": 1},
                        },
                        "fields": "gridProperties.frozenRowCount",
                    }
                },
                {
                    "autoResizeDimensions": {
                        "dimensions": {
                            "sheetId": sheet_id,
                            "dimension": "COLUMNS",
                            "startIndex": 0,
                            "endIndex": col_count,
                        }
                    }
                },
            ]
        },
    ).execute()


def main():
    parser = argparse.ArgumentParser(description="Export leads CSV to Google Sheets")
    parser.add_argument("--input", required=True, help="Path to input CSV file")
    parser.add_argument("--title", required=True, help="Google Sheet title")
    args = parser.parse_args()

    if not os.path.exists(args.input):
        print(f"Input file not found: {args.input}")
        sys.exit(1)

    print(f"Reading {args.input}...")
    headers, rows = read_csv(args.input)
    print(f"  {len(rows)} rows, {len(headers)} columns")

    print("Authenticating with Google...")
    creds = get_credentials()

    sheets_service = build("sheets", "v4", credentials=creds)

    print(f"Creating sheet: {args.title}")
    spreadsheet_id = create_sheet(sheets_service, args.title)

    print("Writing data...")
    write_data(sheets_service, spreadsheet_id, headers, rows)

    print("Formatting header row...")
    format_header_row(sheets_service, spreadsheet_id, len(headers))

    sheet_url = f"https://docs.google.com/spreadsheets/d/{spreadsheet_id}"
    print(f"\nDone.")
    print(f"Google Sheet URL: {sheet_url}")
    return sheet_url


if __name__ == "__main__":
    main()
