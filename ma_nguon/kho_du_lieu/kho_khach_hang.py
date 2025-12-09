import os
from openpyxl import Workbook, load_workbook
# Giả định class KhachHang nằm trong thuc_the.py giống như NhaCungCap
from thuc_the import KhachHang 
from .kho_du_lieu_nen import KhoDuLieuNen

class KhoKhachHang(KhoDuLieuNen):
    def __init__(self, ten_file="khach_hang.xlsx"):
        self.ten_file = ten_file
        # Kiểm tra file tồn tại, nếu chưa thì tạo mới với header
        if not os.path.exists(self.ten_file):
            wb = Workbook()
            ws = wb.active
            ws.title = "KhachHang"
            ws.append(["Ma", "Ten", "LienHe"])
            wb.save(self.ten_file)

    def them(self, kh: KhachHang):
        wb = load_workbook(self.ten_file)
        ws = wb["KhachHang"]
        # Thêm dữ liệu từ object KhachHang
        ws.append([kh.ma, kh.ten, kh.lien_he])
        wb.save(self.ten_file)

    def cap_nhat(self, ma, **truong):
        wb = load_workbook(self.ten_file)
        ws = wb["KhachHang"]
        tim_thay = False
        for row in ws.iter_rows(min_row=2):
            if row[0].value == ma:
                tim_thay = True
                # Cập nhật các trường nếu có trong tham số **truong
                if "ten" in truong: row[1].value = truong["ten"]
                if "lien_he" in truong: row[2].value = truong["lien_he"]
                break
        wb.save(self.ten_file)
        return tim_thay

    def xoa(self, ma):
        wb = load_workbook(self.ten_file)
        ws = wb["KhachHang"]
        tim_thay = False
        for row in ws.iter_rows(min_row=2):
            if row[0].value == ma:
                ws.delete_rows(row[0].row, 1)
                tim_thay = True
                break
        wb.save(self.ten_file)
        return tim_thay

    def lay(self, ma) -> KhachHang | None:
        wb = load_workbook(self.ten_file)
        ws = wb["KhachHang"]
        for row in ws.iter_rows(min_row=2):
            if row[0].value == ma:
                # Trả về đối tượng KhachHang
                return KhachHang(row[0].value, row[1].value, row[2].value)
        return None

    def lay_tat_ca(self) -> list[KhachHang]:
        wb = load_workbook(self.ten_file)
        ws = wb["KhachHang"]
        ds = []
        for row in ws.iter_rows(min_row=2):
            # Tạo danh sách các đối tượng KhachHang
            ds.append(KhachHang(row[0].value, row[1].value, row[2].value))
        return ds

    def tim_kiem(self, dieu_kien_fn):
        # Lọc danh sách khách hàng dựa trên hàm điều kiện (lambda)
        return [kh for kh in self.lay_tat_ca() if dieu_kien_fn(kh)]