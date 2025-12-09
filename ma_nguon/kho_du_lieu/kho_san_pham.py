from openpyxl import Workbook, load_workbook
import os
from thuc_the import SanPham
from .kho_du_lieu_nen import KhoDuLieuNen

class KhoSanPham(KhoDuLieuNen):
    def __init__(self, ten_file="san_pham.xlsx"):
        self.ten_file = ten_file
        if not os.path.exists(self.ten_file):
            wb = Workbook()
            ws = wb.active
            ws.title = "SanPham"
            ws.append(["Ma", "Ten", "DanhMuc", "DonVi"])
            wb.save(self.ten_file)

    def them(self, san_pham: SanPham):
        wb = load_workbook(self.ten_file)
        ws = wb["SanPham"]
        ws.append([san_pham.ma, san_pham.ten, san_pham.danh_muc, san_pham.don_vi])
        wb.save(self.ten_file)

    def cap_nhat(self, ma, **truong):
        wb = load_workbook(self.ten_file)
        ws = wb["SanPham"]
        for row in ws.iter_rows(min_row=2):
            if row[0].value == ma:
                if "ten" in truong: row[1].value = truong["ten"]
                if "danh_muc" in truong: row[2].value = truong["danh_muc"]
                if "don_vi" in truong: row[3].value = truong["don_vi"]
                break
        wb.save(self.ten_file)

    def xoa(self, ma):
        wb = load_workbook(self.ten_file)
        ws = wb["SanPham"]
        for row in ws.iter_rows(min_row=2):
            if row[0].value == ma:
                ws.delete_rows(row[0].row, 1)
                break
        wb.save(self.ten_file)

    def lay(self, ma):
        wb = load_workbook(self.ten_file)
        ws = wb["SanPham"]
        for row in ws.iter_rows(min_row=2):
            if row[0].value == ma:
                return SanPham(row[0].value, row[1].value, row[2].value, row[3].value)
        return None

    def lay_tat_ca(self):
        wb = load_workbook(self.ten_file)
        ws = wb["SanPham"]
        ds = []
        for row in ws.iter_rows(min_row=2):
            ds.append(SanPham(row[0].value, row[1].value, row[2].value, row[3].value))
        return ds

    def tim_kiem(self, dieu_kien_fn):
        return [sp for sp in self.lay_tat_ca() if dieu_kien_fn(sp)]