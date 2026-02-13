import gspread
from google.oauth2.service_account import Credentials

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive"
]


creds = Credentials.from_service_account_file(
    "credentials.json",
    scopes=SCOPES
)

client = gspread.authorize(creds)

SPREADSHEET_ID = "17KW7pHo5fuxr5oUM8W9YjeC77J5mG59_TRRCLEHRzrU"

def write_rows(rows):

    sheet = client.open_by_key(SPREADSHEET_ID).sheet1

    for r in rows:
        sheet.append_row([
            r["event_date"],
            r["match_number"],
            r["home_team"],
            r["away_team"],
            r["team1_score_1plus_odds"],
            r["team2_score_1plus_odds"],
            r["team1_score_2plus_odds"],
            r["team2_score_2plus_odds"],
            r["team1_score_3plus_odds"],
            r["team2_score_3plus_odds"],
        ])
