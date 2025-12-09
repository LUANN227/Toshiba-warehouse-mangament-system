class MucTonKho:
    def __init__(self, san_pham, so_luong: int, so_luong_giu_cho: int = 0):
        self.san_pham = san_pham
        self.so_luong = so_luong
        self.so_luong_giu_cho = so_luong_giu_cho

    def so_luong_kha_dung(self):
        return self.so_luong - self.so_luong_giu_cho

    def __str__(self):
        return f"TonKho {self.san_pham.ten} Tong={self.so_luong} Giu={self.so_luong_giu_cho} KhaDung={self.so_luong_kha_dung()}"