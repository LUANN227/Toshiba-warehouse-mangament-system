class SanPham:
    def __init__(self, ma: str, ten: str, danh_muc: str, don_vi: str):
        self.ma = ma
        self.ten = ten
        self.danh_muc = danh_muc
        self.don_vi = don_vi

    def __str__(self):
        return f"SanPham {self.ma} {self.ten} {self.danh_muc} {self.don_vi}"

