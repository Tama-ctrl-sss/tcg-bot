import gspread
from oauth2client.service_account import ServiceAccountCredentials
from config import SHEET_NAME

# ---------------------------
# GOOGLE SHEETS AUTH
# ---------------------------
scope = [
    "https://spreadsheets.google.com/feeds",
    "https://www.googleapis.com/auth/drive"
]

creds = ServiceAccountCredentials.from_json_keyfile_name("creds.json", scope)
client = gspread.authorize(creds)

sheet = client.open(SHEET_NAME).get_worksheet(0)


# ---------------------------
# GET ALL DATA (SAFE VERSION)
# ---------------------------
def get_all():
    return sheet.get_all_records()


# ---------------------------
# ADD NEW ROW (IMPORTANT FIX)
# ---------------------------
def add_row(row):
    print("ADDING ROW:", row)
    sheet.append_row(row)


# ---------------------------
# DUPLICATE CHECK
# ---------------------------
def exists_duplicate(name, price, date):
    data = get_all()

    for r in data:
        if (
            r.get("Name") == name and
            str(r.get("Price")) == str(price) and
            r.get("Date") == date
        ):
            return True

    return False