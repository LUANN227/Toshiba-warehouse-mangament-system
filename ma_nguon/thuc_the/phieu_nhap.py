from .phieu import Phieu

# thuc_the/phieu_nhap.py
class PhieuNhap(Phieu):
    def __init__(self, ma, trang_thai, ngay_tao, nguoi_tao, nha_cung_cap, ghi_chu=None):
        super().__init__(ma, trang_thai, ngay_tao, nguoi_tao, "PhieuNhap", nha_cung_cap, ghi_chu)

    def doi_tuong_giao_dich(self):
        return f"NhaCungCap {self.doi_tac.ten}"

    def tinh_tong_tien(self):
        return sum(d.thanh_tien_nhap() for d in self.cac_dong)


