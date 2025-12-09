import os
from datetime import datetime
from openpyxl import Workbook, load_workbook
from thuc_the import BienDongKho
from .kho_du_lieu_nen import KhoDuLieuNen

class KhoGiaoDich(KhoDuLieuNen):
    def __init__(self, kho_san_pham, ten_file="bien_dong_kho.xlsx"):
        """
        kho_san_pham: Cần thiết để lấy thông tin sản phẩm từ mã lưu trong lịch sử
        """
        self.ten_file = ten_file
        self.kho_san_pham = kho_san_pham
        
        if not os.path.exists(self.ten_file):
            wb = Workbook()
            ws = wb.active
            ws.title = "BienDongKho"
            # Header các cột
            ws.append([
                "MaPhieu", 
                "MaSanPham", 
                "ThayDoiSoLuong", 
                "TonTruoc", 
                "TonSau", 
                "Loai", 
                "ThoiDiem"
            ])
            wb.save(self.ten_file)

    def them(self, giao_dich_dict: dict):
        """
        Input: giao_dich_dict chứa thông tin biến động.
        Lưu ý: 'thoi_diem' trong dict nên là object datetime, 
        code sẽ tự format thành string khi lưu vào Excel.
        """
        wb = load_workbook(self.ten_file)
        ws = wb["BienDongKho"]
        
        # Xử lý thời gian: Đảm bảo lưu dạng chuỗi chuẩn
        thoi_diem = giao_dich_dict.get("thoi_diem")
        if isinstance(thoi_diem, datetime):
            str_thoi_diem = thoi_diem.strftime("%Y-%m-%d %H:%M:%S")
        else:
            str_thoi_diem = str(thoi_diem)

        ws.append([
            giao_dich_dict.get("ma_phieu"),
            giao_dich_dict.get("ma_san_pham"),
            giao_dich_dict.get("thay_doi_so_luong"),
            giao_dich_dict.get("ton_truoc"),
            giao_dich_dict.get("ton_sau"),
            giao_dich_dict.get("loai"), # Ví dụ: 'Nhap', 'Xuat', 'KiemKe'
            str_thoi_diem
        ])
        wb.save(self.ten_file)

    def lay_tat_ca(self) -> list[BienDongKho]:
        wb = load_workbook(self.ten_file)
        ws = wb["BienDongKho"]
        ds = []
        for row in ws.iter_rows(min_row=2):
            ma_sp = row[1].value
            
            # Tái tạo object SanPham
            san_pham = self.kho_san_pham.lay(ma_sp)
            
            # Chỉ tạo BienDongKho nếu sản phẩm còn tồn tại trong hệ thống
            if san_pham:
                # Chuyển đổi chuỗi thời gian từ Excel về datetime object
                str_thoi_diem = row[6].value
                try:
                    thoi_diem_obj = datetime.strptime(str_thoi_diem, "%Y-%m-%d %H:%M:%S")
                except (ValueError, TypeError):
                    thoi_diem_obj = datetime.now() # Fallback nếu lỗi format

                bd = BienDongKho(
                    ma_phieu=row[0].value,
                    san_pham=san_pham,
                    thay_doi_so_luong=row[2].value,
                    ton_truoc=row[3].value,
                    ton_sau=row[4].value,
                    loai=row[5].value,
                    thoi_diem=thoi_diem_obj
                )
                ds.append(bd)
        return ds

    def lay_theo_san_pham(self, ma_san_pham: str) -> list[BienDongKho]:
        """Lọc lịch sử biến động của một sản phẩm cụ thể"""
        tat_ca = self.lay_tat_ca()
        return [bd for bd in tat_ca if bd.san_pham.ma == ma_san_pham]

    def lay_theo_phieu(self, ma_phieu: str) -> list[BienDongKho]:
        """Lấy chi tiết biến động của một phiếu cụ thể (Phiếu nhập/xuất)"""
        tat_ca = self.lay_tat_ca()
        return [bd for bd in tat_ca if bd.ma_phieu == ma_phieu]

    def lay_theo_thoi_gian(self, tu_ngay: str, den_ngay: str) -> list[BienDongKho]:
        """
        Lọc theo khoảng thời gian.
        Input: Chuỗi ngày dạng 'YYYY-MM-DD' hoặc 'YYYY-MM-DD HH:MM:SS'
        """
        # Chuyển đổi input string thành datetime để so sánh
        # Giả định input chỉ là ngày (YYYY-MM-DD), ta sẽ ép kiểu để so sánh chính xác
        try:
            # Gán mốc 00:00:00 cho từ ngày
            dt_tu = datetime.strptime(tu_ngay, "%Y-%m-%d") if len(tu_ngay) == 10 else datetime.strptime(tu_ngay, "%Y-%m-%d %H:%M:%S")
            
            # Gán mốc 23:59:59 cho đến ngày (nếu input chỉ là ngày) để lấy trọn vẹn ngày đó
            if len(den_ngay) == 10:
                dt_den = datetime.strptime(den_ngay, "%Y-%m-%d").replace(hour=23, minute=59, second=59)
            else:
                dt_den = datetime.strptime(den_ngay, "%Y-%m-%d %H:%M:%S")
                
        except ValueError:
            return [] # Trả về rỗng nếu format ngày sai

        tat_ca = self.lay_tat_ca()
        
        # Lọc dữ liệu
        ket_qua = []
        for bd in tat_ca:
            if dt_tu <= bd.thoi_diem <= dt_den:
                ket_qua.append(bd)
                
        return ket_qua