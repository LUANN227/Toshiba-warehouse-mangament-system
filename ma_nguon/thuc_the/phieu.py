
from abc import ABC, abstractmethod
from datetime import datetime

class TrangThaiPhieu:
    MOI = "Moi"
    DA_DUYET = "DaDuyet"
    HOAN_THANH = "HoanThanh"
    HUY = "Huy"

    @classmethod
    def danh_sach_trang_thai(cls):
        return [cls.MOI, cls.DA_DUYET, cls.HOAN_THANH, cls.HUY]

    @classmethod
    def hop_le(cls, trang_thai: str) -> bool:
        return trang_thai in cls.danh_sach_trang_thai()
    
class Phieu(ABC):
    def __init__(self, ma: str, trang_thai: str, ngay_tao: datetime, nguoi_tao: str,
                 loai_phieu: str, doi_tac, ghi_chu: str = None):
        if not TrangThaiPhieu.hop_le(trang_thai):
            raise ValueError(f"Trang thai {trang_thai} khong hop le")
        self.ma = ma
        self.trang_thai = trang_thai
        self.ngay_tao = ngay_tao
        self.nguoi_tao = nguoi_tao
        self.cac_dong = []
        self.ghi_chu = ghi_chu
        self.loai_phieu = loai_phieu
        self.doi_tac = doi_tac

    def them_dong(self, dong):
        self.cac_dong.append(dong)

    def tong_so_luong(self):
        return sum(d.so_luong for d in self.cac_dong)

    def tong_thanh_tien(self):
        return sum(d.thanh_tien for d in self.cac_dong)

    @abstractmethod
    def doi_tuong_giao_dich(self):
        pass

    def __str__(self):
        return f"{self.loai_phieu} {self.ma} TT={self.trang_thai} Ngay={self.ngay_tao.strftime('%Y-%m-%d %H:%M:%S')} SL={self.tong_so_luong()} Tien={self.tong_thanh_tien()} DoiTac={self.doi_tuong_giao_dich()}"
