import os
from datetime import datetime
from openpyxl import Workbook, load_workbook
from thuc_the import PhieuNhap, PhieuXuat, DongPhieu
from .kho_du_lieu_nen import KhoDuLieuNen
from .kho_nha_cung_cap import KhoNhaCungCap
from .kho_khach_hang import KhoKhachHang
from .kho_san_pham import KhoSanPham



# ==============================================================================
# 1. KHO PHIẾU NHẬP
# ==============================================================================
class KhoPhieuNhap(KhoDuLieuNen):
    def __init__(self, kho_nha_cung_cap: KhoNhaCungCap, kho_san_pham: KhoSanPham, ten_file="phieu_nhap.xlsx"):
        """
        Quản lý việc lưu trữ Phiếu Nhập.
        Cần: kho_nha_cung_cap (để lấy thông tin đối tác)
             kho_san_pham (để lấy thông tin hàng hóa)
        """
        self.ten_file = ten_file
        self.kho_nha_cung_cap = kho_nha_cung_cap
        self.kho_san_pham = kho_san_pham
        
        if not os.path.exists(self.ten_file):
            wb = Workbook()
            # Sheet 1: Header (Thông tin chung)
            ws = wb.active
            ws.title = "PhieuNhap"
            ws.append(["Ma", "TrangThai", "NgayTao", "NguoiTao", "MaNhaCungCap", "GhiChu"])
            # Sheet 2: Detail (Chi tiết sản phẩm)
            ws_ct = wb.create_sheet("ChiTietPhieuNhap")
            ws_ct.append(["MaPhieu", "MaSanPham", "SoLuong", "DonGia"])
            wb.save(self.ten_file)

    def them(self, phieu_dict: dict):
        wb = load_workbook(self.ten_file)
        
        # 1. Lưu Header
        ws = wb["PhieuNhap"]
        ws.append([
            phieu_dict.get("ma"),
            phieu_dict.get("trang_thai"),
            phieu_dict.get("ngay_tao"),
            phieu_dict.get("nguoi_tao"),
            phieu_dict.get("ma_nha_cung_cap"),
            phieu_dict.get("ghi_chu", "")
        ])
        
        # 2. Lưu Chi Tiết
        ws_ct = wb["ChiTietPhieuNhap"]
        ma_phieu = phieu_dict.get("ma")
        for dong in phieu_dict.get("chi_tiet", []):
            ws_ct.append([
                ma_phieu,
                dong.get("ma_san_pham"),
                dong.get("so_luong"),
                dong.get("don_gia")
            ])
            
        wb.save(self.ten_file)

    def lay(self, ma: str) -> PhieuNhap | None:
        wb = load_workbook(self.ten_file)
        ws = wb["PhieuNhap"]
        ws_ct = wb["ChiTietPhieuNhap"]
        
        # --- Tìm Header ---
        data_phieu = None
        for row in ws.iter_rows(min_row=2, values_only=True):
            if row[0] == ma:
                data_phieu = row
                break
        
        if not data_phieu: return None

        # --- Tái tạo Object ---
        # Sử dụng kho_nha_cung_cap để lấy object NhaCungCap thật
        ncc = self.kho_nha_cung_cap.lay(data_phieu[4])
        
        # Xử lý ngày tháng
        ngay_tao = data_phieu[2]
        if isinstance(ngay_tao, str):
            try: ngay_tao = datetime.strptime(ngay_tao, '%Y-%m-%d %H:%M:%S')
            except: ngay_tao = datetime.now()

        phieu = PhieuNhap(
            ma=data_phieu[0],
            trang_thai=data_phieu[1],
            ngay_tao=ngay_tao,
            nguoi_tao=data_phieu[3],
            nha_cung_cap=ncc,
            ghi_chu=data_phieu[5]
        )

        # --- Nạp Chi Tiết ---
        for row in ws_ct.iter_rows(min_row=2, values_only=True):
            if row[0] == ma: # Nếu khớp mã phiếu
                sp = self.kho_san_pham.lay(row[1]) # Lấy object Sản Phẩm
                if sp:
                    dong = DongPhieu(san_pham=sp, so_luong=row[2], don_gia=row[3])
                    phieu.them_dong(dong)
                    
        return phieu

    def lay_tat_ca(self) -> list[PhieuNhap]:
        wb = load_workbook(self.ten_file)
        ws = wb["PhieuNhap"]
        ds_ma = [row[0] for row in ws.iter_rows(min_row=2, values_only=True)]
        return [self.lay(ma) for ma in ds_ma if self.lay(ma)]
    
    def lay_theo_trang_thai(self, trang_thai: str) -> list[PhieuNhap]:
        return [p for p in self.lay_tat_ca() if p.trang_thai == trang_thai]

    def cap_nhat(self, ma: str, **truong) -> bool:
        wb = load_workbook(self.ten_file)
        ws = wb["PhieuNhap"]
        found = False
        for row in ws.iter_rows(min_row=2):
            if row[0].value == ma:
                if "trang_thai" in truong:
                    row[1].value = truong["trang_thai"]
                if "ghi_chu" in truong:
                    row[5].value = truong["ghi_chu"]
                found = True
                break
        wb.save(self.ten_file)
        return found


    def xoa(self, ma: str) -> bool:
        """Xóa phiếu nhập theo mã"""
        wb = load_workbook(self.ten_file)
        ws = wb["PhieuNhap"]
        ws_ct = wb["ChiTietPhieuNhap"]
        tim_thay = False
        
        # Xóa header
        for row_idx, row in enumerate(ws.iter_rows(min_row=2), start=2):
            if row[0].value == ma:
                ws.delete_rows(row_idx)
                tim_thay = True
                break
        
        # Xóa chi tiết
        rows_to_delete = []
        for row_idx, row in enumerate(ws_ct.iter_rows(min_row=2), start=2):
            if row[0].value == ma:
                rows_to_delete.append(row_idx)
        for row_idx in reversed(rows_to_delete):
            ws_ct.delete_rows(row_idx)
        
        wb.save(self.ten_file)
        return tim_thay

    def tim_kiem(self, dieu_kien_fn) -> list[PhieuNhap]:
        """Tìm kiếm theo điều kiện"""
        tat_ca = self.lay_tat_ca()
        return [phieu for phieu in tat_ca if dieu_kien_fn(phieu)]


# ==============================================================================
# 2. KHO PHIẾU XUẤT
# ==============================================================================
class KhoPhieuXuat(KhoDuLieuNen):
    def __init__(self, kho_khach_hang: KhoKhachHang, kho_san_pham: KhoSanPham, ten_file="phieu_xuat.xlsx"):
        """
        Quản lý việc lưu trữ Phiếu Xuất.
        Cần: kho_khach_hang (để lấy thông tin đối tác)
             kho_san_pham (để lấy thông tin hàng hóa)
        """
        self.ten_file = ten_file
        self.kho_khach_hang = kho_khach_hang
        self.kho_san_pham = kho_san_pham
        
        if not os.path.exists(self.ten_file):
            wb = Workbook()
            # Sheet 1: Header
            ws = wb.active
            ws.title = "PhieuXuat"
            ws.append(["Ma", "TrangThai", "NgayTao", "NguoiTao", "MaKhachHang", "GhiChu"])
            # Sheet 2: Detail
            ws_ct = wb.create_sheet("ChiTietPhieuXuat")
            ws_ct.append(["MaPhieu", "MaSanPham", "SoLuong", "DonGia"])
            wb.save(self.ten_file)

    def them(self, phieu_dict: dict):
        wb = load_workbook(self.ten_file)
        
        # 1. Header
        ws = wb["PhieuXuat"]
        ws.append([
            phieu_dict.get("ma"),
            phieu_dict.get("trang_thai"),
            phieu_dict.get("ngay_tao"),
            phieu_dict.get("nguoi_tao"),
            phieu_dict.get("ma_khach_hang"),
            phieu_dict.get("ghi_chu", "")
        ])
        
        # 2. Detail
        ws_ct = wb["ChiTietPhieuXuat"]
        ma_phieu = phieu_dict.get("ma")
        for dong in phieu_dict.get("chi_tiet", []):
            ws_ct.append([
                ma_phieu,
                dong.get("ma_san_pham"),
                dong.get("so_luong"),
                dong.get("don_gia")
            ])
        wb.save(self.ten_file)

    def lay(self, ma: str) -> PhieuXuat | None:
        wb = load_workbook(self.ten_file)
        ws = wb["PhieuXuat"]
        ws_ct = wb["ChiTietPhieuXuat"]
        
        # --- Tìm Header ---
        data_phieu = None
        for row in ws.iter_rows(min_row=2, values_only=True):
            if row[0] == ma:
                data_phieu = row
                break
        
        if not data_phieu: return None
        
        # --- Tái tạo Object ---
        # Sử dụng kho_khach_hang để lấy object KhachHang thật
        kh = self.kho_khach_hang.lay(data_phieu[4])
        
        ngay_tao = data_phieu[2]
        if isinstance(ngay_tao, str):
            try: ngay_tao = datetime.strptime(ngay_tao, '%Y-%m-%d %H:%M:%S')
            except: ngay_tao = datetime.now()

        phieu = PhieuXuat(
            ma=data_phieu[0],
            trang_thai=data_phieu[1],
            ngay_tao=ngay_tao,
            nguoi_tao=data_phieu[3],
            khach_hang=kh,
            ghi_chu=data_phieu[5]
        )

        # --- Nạp Chi Tiết ---
        for row in ws_ct.iter_rows(min_row=2, values_only=True):
            if row[0] == ma:
                sp = self.kho_san_pham.lay(row[1])
                if sp:
                    dong = DongPhieu(san_pham=sp, so_luong=row[2], don_gia=row[3])
                    phieu.them_dong(dong)
                    
        return phieu

    def lay_tat_ca(self) -> list[PhieuXuat]:
        wb = load_workbook(self.ten_file)
        ws = wb["PhieuXuat"]
        ds_ma = [row[0] for row in ws.iter_rows(min_row=2, values_only=True)]
        return [self.lay(ma) for ma in ds_ma if self.lay(ma)]

    def lay_theo_trang_thai(self, trang_thai: str) -> list[PhieuXuat]:
        return [p for p in self.lay_tat_ca() if p.trang_thai == trang_thai]

    # kho_du_lieu/kho_phieu.py
    
    def cap_nhat(self, ma: str, **truong) -> bool:
        wb = load_workbook(self.ten_file)
        ws = wb["PhieuXuat"]
        found = False
        for row in ws.iter_rows(min_row=2):
            if row[0].value == ma:
                if "trang_thai" in truong:
                    row[1].value = truong["trang_thai"]
                if "ghi_chu" in truong:
                    row[5].value = truong["ghi_chu"]
                found = True
                break
        wb.save(self.ten_file)
        return found



    def xoa(self, ma: str) -> bool:
        """Xóa phiếu xuất theo mã"""
        wb = load_workbook(self.ten_file)
        ws = wb["PhieuXuat"]
        ws_ct = wb["ChiTietPhieuXuat"]
        tim_thay = False
        
        # Xóa header
        for row_idx, row in enumerate(ws.iter_rows(min_row=2), start=2):
            if row[0].value == ma:
                ws.delete_rows(row_idx)
                tim_thay = True
                break
        
        # Xóa chi tiết
        rows_to_delete = []
        for row_idx, row in enumerate(ws_ct.iter_rows(min_row=2), start=2):
            if row[0].value == ma:
                rows_to_delete.append(row_idx)
        for row_idx in reversed(rows_to_delete):
            ws_ct.delete_rows(row_idx)
        
        wb.save(self.ten_file)
        return tim_thay

    def tim_kiem(self, dieu_kien_fn) -> list[PhieuXuat]:
        """Tìm kiếm theo điều kiện"""
        tat_ca = self.lay_tat_ca()
        return [phieu for phieu in tat_ca if dieu_kien_fn(phieu)]