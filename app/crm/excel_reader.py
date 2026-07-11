from openpyxl import load_workbook


class ExcelReader:
    def __init__(self, file_path):
        self.file_path = file_path

    def get_pending_leads(self):
        workbook = load_workbook(self.file_path)
        sheet = workbook.active

        headers = [cell.value for cell in sheet[1]]

        pending_leads = []

        for row in sheet.iter_rows(min_row=2, values_only=True):
            lead = dict(zip(headers, row))

            if str(lead["Status"]).strip().lower() == "pending":
                pending_leads.append(lead)

        return pending_leads