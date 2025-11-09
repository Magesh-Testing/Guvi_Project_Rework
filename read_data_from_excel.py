import openpyxl
import os

def _get_credentials(status_filter=None, file_path="test_data/user_credentials.xlsx", sheet_name="test_data"):
    workbook = openpyxl.load_workbook(file_path)
    sheet = workbook[sheet_name]
    credentials=[]

    for row in range(2, sheet.max_row + 1):
        username = sheet.cell(row=row, column=1).value
        password = sheet.cell(row=row, column=2).value
        status = sheet.cell(row=row, column=3).value
        if status_filter is None or str(status).strip().lower() == status_filter:
            credentials.append((username, password))
    workbook.close()
    return credentials

def get_valid_credentials(file_path="test_data/user_credentials.xlsx", sheet_name="test_data"):
    return _get_credentials("valid", file_path, sheet_name)

def get_invalid_credentials(file_path="test_data/user_credentials.xlsx", sheet_name="test_data"):
    return _get_credentials("invalid", file_path, sheet_name)

def read_data():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    excel_path = os.path.join(base_dir, "test_data", "user_credentials.xlsx")
    if not os.path.exists(excel_path):
       raise FileNotFoundError(f"Excel file missing at: {excel_path}")

    workbook = openpyxl.load_workbook(excel_path)
    sheet = workbook.active

    data = [
       (sheet.cell(row=row, column=1).value,
        sheet.cell(row=row, column=2).value)
       for row in range(2, sheet.max_row + 1)
        ]

    workbook.close()
    return data