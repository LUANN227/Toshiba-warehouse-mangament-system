from datetime import datetime

class BienDongKho:
    def __init__(self, ma_phieu: str, san_pham, thay_doi_so_luong: int,
                 ton_truoc: int, ton_sau: int, loai: str, thoi_diem: datetime):
        self.ma_phieu = ma_phieu
        self.san_pham = san_pham
        self.thay_doi_so_luong = thay_doi_so_luong
        self.ton_truoc = ton_truoc
        self.ton_sau = ton_sau
        self.loai = loai
        self.thoi_diem = thoi_diem

    def __str__(self):
        return (
            f"BienDongKho {self.ma_phieu} {self.san_pham.ten}\n"
            f"ThayDoi={self.thay_doi_so_luong}\n"
            f"Ton {self.ton_truoc}->{self.ton_sau}\n"
            f"Loai={self.loai}\n"
            f"ThoiDiem={self.thoi_diem.strftime('%Y-%m-%d %H:%M:%S')}"
        )
