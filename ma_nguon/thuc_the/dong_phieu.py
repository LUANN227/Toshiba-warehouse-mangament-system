class DongPhieu:
    def __init__(self, san_pham, so_luong, don_gia,
                 phi_van_chuyen=0.0, thue=0.0,
                 chiet_khau=0.0, voucher=0.0):
        self.san_pham = san_pham
        self.so_luong = so_luong
        self.don_gia = don_gia
        self.phi_van_chuyen = phi_van_chuyen
        self.thue = thue          # tỷ lệ thuế (ví dụ 0.1 = 10%)
        self.chiet_khau = chiet_khau  # tỷ lệ chiết khấu (ví dụ 0.05 = 5%)
        self.voucher = voucher    # số tiền giảm cố định

    def thanh_tien_nhap(self):
        base = self.so_luong * self.don_gia
        return base + self.phi_van_chuyen + base * self.thue

    def thanh_tien_xuat(self):
        base = self.so_luong * self.don_gia
        return max(base - self.voucher - base * self.chiet_khau, 0)

    def __str__(self):
        return (
            f"DongPhieu | Sản phẩm: {self.san_pham.ten} | "
            f"SL={self.so_luong} | Giá={self.don_gia:,.0f} | "
            f"PhíVC={self.phi_van_chuyen:,.0f} | Thuế={self.thue*100:.1f}% | "
            f"Voucher={self.voucher:,.0f} | CK={self.chiet_khau*100:.1f}% | "
            f"Tiền nhập={self.thanh_tien_nhap():,.0f} | "
            f"Tiền xuất={self.thanh_tien_xuat():,.0f}"
        )