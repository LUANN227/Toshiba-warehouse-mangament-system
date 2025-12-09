# dich_vu_phieu.py
from thuc_the import PhieuNhap, PhieuXuat, TrangThaiPhieu
from kho_du_lieu import KhoSanPham, KhoNhaCungCap, KhoKhachHang, KhoTonKho, KhoPhieuNhap, KhoPhieuXuat
from .thanh_phan_dich_vu_phieu import TrinhXacThucPhieu, TrinhTaoPhieu, DichVuTonKho

class DichVuPhieu:
    """Facade cho dịch vụ phiếu nhập/xuất"""

    def __init__(self,
                 kho_san_pham: KhoSanPham,
                 kho_nha_cung_cap: KhoNhaCungCap,
                 kho_khach_hang: KhoKhachHang,
                 kho_ton_kho: KhoTonKho,
                 kho_phieu_nhap: KhoPhieuNhap,
                 kho_phieu_xuat: KhoPhieuXuat):
        self.kho_san_pham = kho_san_pham
        self.kho_nha_cung_cap = kho_nha_cung_cap
        self.kho_khach_hang = kho_khach_hang
        self.kho_ton_kho = kho_ton_kho
        self.kho_phieu_nhap = kho_phieu_nhap
        self.kho_phieu_xuat = kho_phieu_xuat

        # Khởi tạo các thành phần
        self.validator = TrinhXacThucPhieu(kho_san_pham, kho_nha_cung_cap, kho_khach_hang, kho_ton_kho)
        self.creator = TrinhTaoPhieu(kho_phieu_nhap, kho_phieu_xuat, self.validator)
        # FIX: truyền đủ 2 tham số
        self.dich_vu_ton_kho = DichVuTonKho(kho_ton_kho, kho_san_pham)

    def tao_phieu_nhap(self, ma_nha_cung_cap: str, cac_dong_data: list[dict], ghi_chu: str = None) -> PhieuNhap:
        return self.creator.tao_phieu_nhap(ma_nha_cung_cap, cac_dong_data, ghi_chu)

    def tao_phieu_xuat(self, ma_khach_hang: str, cac_dong_data: list[dict], ghi_chu: str = None) -> PhieuXuat:
        return self.creator.tao_phieu_xuat(ma_khach_hang, cac_dong_data, ghi_chu)

    def xac_nhan_phieu_nhap(self, ma_phieu: str):
        phieu = self.kho_phieu_nhap.lay(ma_phieu)
        if not phieu:
            raise ValueError(f"Không tìm thấy phiếu {ma_phieu}")
        if phieu.trang_thai != TrangThaiPhieu.MOI:
            raise ValueError("Phiếu không ở trạng thái Mới")

        for dong in phieu.cac_dong:
            self.dich_vu_ton_kho.tang_ton(dong.san_pham.ma, dong.so_luong)

        phieu.trang_thai = TrangThaiPhieu.DA_DUYET
        # FIX: lưu trạng thái vào Excel
        self.kho_phieu_nhap.cap_nhat(ma_phieu, trang_thai=TrangThaiPhieu.DA_DUYET)
        print(f"✅ Đã xác nhận phiếu nhập {ma_phieu}")

    def xac_nhan_phieu_xuat(self, ma_phieu: str):
        phieu = self.kho_phieu_xuat.lay(ma_phieu)
        if not phieu:
            raise ValueError(f"Không tìm thấy phiếu {ma_phieu}")
        if phieu.trang_thai != TrangThaiPhieu.MOI:
            raise ValueError("Phiếu không ở trạng thái Mới")

        for dong in phieu.cac_dong:
            self.dich_vu_ton_kho.giam_ton(dong.san_pham.ma, dong.so_luong)

        phieu.trang_thai = TrangThaiPhieu.DA_DUYET
        # FIX: lưu trạng thái vào Excel
        self.kho_phieu_xuat.cap_nhat(ma_phieu, trang_thai=TrangThaiPhieu.DA_DUYET)
        print(f"✅ Đã xác nhận phiếu xuất {ma_phieu}")

    def lay_tat_ca_phieu_nhap(self) -> list[PhieuNhap]:
        return self.kho_phieu_nhap.lay_tat_ca()

    def lay_tat_ca_phieu_xuat(self) -> list[PhieuXuat]:
        return self.kho_phieu_xuat.lay_tat_ca()

    def lay_tat_ca(self) -> list:
        return self.lay_tat_ca_phieu_nhap() + self.lay_tat_ca_phieu_xuat()