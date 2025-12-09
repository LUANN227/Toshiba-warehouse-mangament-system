import os
from openpyxl import Workbook, load_workbook
from thuc_the import MucTonKho  # Import class MucTonKho bạn đã cung cấp
from .kho_du_lieu_nen import KhoDuLieuNen

class KhoTonKho(KhoDuLieuNen):
    def __init__(self, kho_san_pham, ten_file="ton_kho.xlsx"):
        """
        kho_san_pham: Là đối tượng KhoSanPham để lấy thông tin sản phẩm đầy đủ từ mã.
        """
        self.ten_file = ten_file
        self.kho_san_pham = kho_san_pham
        
        if not os.path.exists(self.ten_file):
            wb = Workbook()
            ws = wb.active
            ws.title = "TonKho"
            # Excel sẽ lưu: MaSanPham, SoLuong, SoLuongGiuCho
            ws.append(["MaSanPham", "SoLuong", "SoLuongGiuCho"])
            wb.save(self.ten_file)

    def them(self, muc_ton_dict: dict):
        """
        Input: muc_ton_dict có dạng {"ma_san_pham": "SP01", "so_luong": 100, "so_luong_giu_cho": 5}
        """
        wb = load_workbook(self.ten_file)
        ws = wb["TonKho"]
        
        # Trích xuất dữ liệu từ dict
        ma_sp = muc_ton_dict.get("ma_san_pham")
        so_luong = muc_ton_dict.get("so_luong", 0)
        so_luong_giu_cho = muc_ton_dict.get("so_luong_giu_cho", 0)

        # Kiểm tra trùng lặp (nếu cần) - ở đây tôi append thẳng
        ws.append([ma_sp, so_luong, so_luong_giu_cho])
        wb.save(self.ten_file)

    def cap_nhat(self, muc_ton_dict: dict):
        """
        Input: muc_ton_dict cần có "ma_san_pham" để tìm, và các trường cần sửa
        """
        wb = load_workbook(self.ten_file)
        ws = wb["TonKho"]
        tim_thay = False
        
        ma_can_sua = muc_ton_dict.get("ma_san_pham")

        for row in ws.iter_rows(min_row=2):
            # So sánh cột MaSanPham (cột 0)
            if row[0].value == ma_can_sua:
                tim_thay = True
                # Cập nhật nếu key tồn tại trong dict
                if "so_luong" in muc_ton_dict:
                    row[1].value = muc_ton_dict["so_luong"]
                if "so_luong_giu_cho" in muc_ton_dict:
                    row[2].value = muc_ton_dict["so_luong_giu_cho"]
                break
        
        wb.save(self.ten_file)
        return tim_thay

    def lay_muc_ton(self, ma: str) -> MucTonKho | None:
        """
        Lấy mục tồn kho dựa trên Mã Sản Phẩm
        """
        wb = load_workbook(self.ten_file)
        ws = wb["TonKho"]
        
        for row in ws.iter_rows(min_row=2):
            if row[0].value == ma:
                ma_sp = row[0].value
                so_luong = row[1].value
                so_luong_giu_cho = row[2].value
                
                # Gọi sang kho_san_pham để lấy object SanPham
                san_pham_obj = self.kho_san_pham.lay(ma_sp)
                
                # Nếu tìm thấy sản phẩm, tạo và trả về MucTonKho
                if san_pham_obj:
                    return MucTonKho(san_pham_obj, so_luong, so_luong_giu_cho)
        return None

    def lay_tat_ca(self) -> list[MucTonKho]:
        wb = load_workbook(self.ten_file)
        ws = wb["TonKho"]
        ds = []
        for row in ws.iter_rows(min_row=2):
            ma_sp = row[0].value
            so_luong = row[1].value
            so_luong_giu_cho = row[2].value
            
            san_pham_obj = self.kho_san_pham.lay(ma_sp)
            
            if san_pham_obj:
                ds.append(MucTonKho(san_pham_obj, so_luong, so_luong_giu_cho))
        return ds

    def lay(self, ma: str) -> MucTonKho | None:
        """Lấy mục tồn kho theo mã sản phẩm (implement abstract method)"""
        return self.lay_muc_ton(ma)

    def xoa(self, ma: str) -> bool:
        """Xóa mục tồn kho theo mã sản phẩm"""
        wb = load_workbook(self.ten_file)
        ws = wb["TonKho"]
        tim_thay = False
        
        for row_idx, row in enumerate(ws.iter_rows(min_row=2), start=2):
            if row[0].value == ma:
                ws.delete_rows(row_idx)
                tim_thay = True
                break
        
        wb.save(self.ten_file)
        return tim_thay

    def tim_kiem(self, dieu_kien_fn) -> list[MucTonKho]:
        """Tìm kiếm theo điều kiện"""
        tat_ca = self.lay_tat_ca()
        return [item for item in tat_ca if dieu_kien_fn(item)]