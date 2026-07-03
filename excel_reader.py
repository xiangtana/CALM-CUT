from openpyxl import load_workbook

def read_excel(path):
    wb = load_workbook(path, data_only=True)
    print(wb.sheetnames)
