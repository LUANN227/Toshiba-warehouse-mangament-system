import os
from openpyxl import Workbook, load_workbook
from thuc_the import NhaCungCap
from .kho_du_lieu_nen import KhoDuLieuNen

class KhoNhaCungCap(KhoDuLieuNen):
    def __init__(self, ten_file="nha_cung_cap.xlsx"):
        self.ten_file = ten_file
        if not os.path.exists(self.ten_file):
            wb = Workbook()
            ws = wb.active
            ws.title = "NhaCungCap"
            ws.append(["Ma", "Ten", "LienHe"])
            wb.save(self.ten_file)

    def them(self, ncc: NhaCungCap):
        wb = load_workbook(self.ten_file)
        ws = wb["NhaCungCap"]
        ws.append([ncc.ma, ncc.ten, ncc.lien_he])
        wb.save(self.ten_file)

    def cap_nhat(self, ma, **truong):
        wb = load_workbook(self.ten_file)
        ws = wb["NhaCungCap"]
        tim_thay = False
        for row in ws.iter_rows(min_row=2):
            if row[0].value == ma:
                tim_thay = True
                if "ten" in truong: row[1].value = truong["ten"]
                if "lien_he" in truong: row[2].value = truong["lien_he"]
                break
        wb.save(self.ten_file)
        return tim_thay

    def xoa(self, ma):
        wb = load_workbook(self.ten_file)
        ws = wb["NhaCungCap"]
        tim_thay = False
        for row in ws.iter_rows(min_row=2):
            if row[0].value == ma:
                ws.delete_rows(row[0].row, 1)
                tim_thay = True
                break
        wb.save(self.ten_file)
        return tim_thay

    def lay(self, ma) -> NhaCungCap | None:
        wb = load_workbook(self.ten_file)
        ws = wb["NhaCungCap"]
        for row in ws.iter_rows(min_row=2):
            if row[0].value == ma:
                return NhaCungCap(row[0].value, row[1].value, row[2].value)
        return None

    def lay_tat_ca(self) -> list[NhaCungCap]:
        wb = load_workbook(self.ten_file)
        ws = wb["NhaCungCap"]
        ds = []
        for row in ws.iter_rows(min_row=2):
            ds.append(NhaCungCap(row[0].value, row[1].value, row[2].value))
        return ds

    def tim_kiem(self, dieu_kien_fn):
        return [ncc for ncc in self.lay_tat_ca() if dieu_kien_fn(ncc)]