from .phieu import Phieu

class PhieuXuat(Phieu):
    def __init__(self, ma, trang_thai, ngay_tao, nguoi_tao, khach_hang, ghi_chu=None):
        super().__init__(ma, trang_thai, ngay_tao, nguoi_tao, "PhieuXuat", khach_hang, ghi_chu)

    def doi_tuong_giao_dich(self):
        return f"KhachHang {self.doi_tac.ten}"
    
    def tinh_tong_tien(self):
        return sum(d.thanh_tien_xuat() for d in self.cac_dong)

