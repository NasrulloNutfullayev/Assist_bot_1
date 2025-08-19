from openpyxl.styles import Border, Side
import openpyxl
from openpyxl.styles import Alignment, Font

def create_excel(columns: list, data: list, file_path: str):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.append(["№"] + columns)  
    for idx, row in enumerate(data, start=1):
        ws.append([idx] + row)  

    for col in ws.columns:
        max_length = 0
        col_letter = col[0].column_letter
        for cell in col:
            cell.alignment = Alignment(horizontal="center", vertical="center")
            if cell.value:
                max_length = max(max_length, len(str(cell.value)))

        ws.column_dimensions[col_letter].width = max_length + 2

    ws.column_dimensions["A"].width += 2

    ws.row_dimensions[1].height = 40

    bold_font = Font(bold=True)

    for cell in ws[1]:  
        cell.font = bold_font

    for cell in ws["A"]:
        cell.font = bold_font

    for row in ws.iter_rows(min_row=2):
        ws.row_dimensions[row[0].row].height = 20

    thin_border = Border(
    left=Side(style="thin"),
    right=Side(style="thin"),
    top=Side(style="thin"),
    bottom=Side(style="thin")
)
    for row in ws.iter_rows():
        for cell in row:
            cell.border = thin_border
    
    wb.save(file_path)