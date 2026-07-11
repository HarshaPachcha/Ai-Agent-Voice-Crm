from openpyxl import load_workbook
from datetime import datetime


class ExcelWriter:

    def __init__(self, file_path):
        self.file_path = file_path

    def update_lead(
        self,
        lead_id,
        status,
        qualification,
        requirements,
        objections,
        meeting_date,
        meeting_time,
        follow_up_date,
        summary
    ):

        workbook = load_workbook(self.file_path)
        sheet = workbook.active

        headers = [cell.value for cell in sheet[1]]

        column_map = {}

        for index, header in enumerate(headers, start=1):
            column_map[header] = index

        for row in range(2, sheet.max_row + 1):

            if sheet.cell(row=row, column=1).value == lead_id:

                sheet.cell(row=row, column=column_map["Status"]).value = status
                sheet.cell(row=row, column=column_map["Qualification"]).value = qualification
                sheet.cell(row=row, column=column_map["Customer Requirements"]).value = requirements
                sheet.cell(row=row, column=column_map["Objections Raised"]).value = objections
                sheet.cell(row=row, column=column_map["Meeting Date"]).value = meeting_date
                sheet.cell(row=row, column=column_map["Meeting Time"]).value = meeting_time
                sheet.cell(row=row, column=column_map["Follow-up Date"]).value = follow_up_date
                sheet.cell(row=row, column=column_map["Conversation Summary"]).value = summary
                sheet.cell(row=row, column=column_map["Last Contacted"]).value = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

                break

        workbook.save(self.file_path)