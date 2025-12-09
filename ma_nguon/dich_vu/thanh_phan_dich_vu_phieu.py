# thanh_phan_dich_vu_phieu.py
# Các thành phần xây dựng dịch vụ phiếu: Validator, Creator, Workflow

import datetime
from thuc_the import (
    SanPham, MucTonKho, NhaCungCap, KhachHang, DongPhieu, 
    Phieu, PhieuNhap, PhieuXuat, BienDongKho, TrangThaiPhieu
)
from kho_du_lieu import (KhoSanPham, KhoNhaCungCap, KhoKhachHang, KhoTonKho, KhoPhieuNhap, KhoPhieuXuat, KhoGiaoDich)
from .dich_vu_ton_kho import DichVuTonKho


class TrinhXacThucPhieu:
    """Validator cho phiếu nhập/xuất"""
    
    def __init__(self, kho_san_pham: KhoSanPham, kho_nha_cung_cap: KhoNhaCungCap, 
                 kho_khach_hang: KhoKhachHang, kho_ton_kho: KhoTonKho):
        self.kho_san_pham = kho_san_pham
        self.kho_nha_cung_cap = kho_nha_cung_cap
        self.kho_khach_hang = kho_khach_hang
        self.kho_ton_kho = kho_ton_kho

    def xac_thuc_san_pham(self, ma_san_pham: str) -> bool:
        return self.kho_san_pham.lay(ma_san_pham) is not None

    def xac_thuc_nha_cung_cap(self, ma_nha_cung_cap: str) -> bool:
        return self.kho_nha_cung_cap.lay(ma_nha_cung_cap) is not None

    def xac_thuc_khach_hang(self, ma_khach_hang: str) -> bool:
        return self.kho_khach_hang.lay(ma_khach_hang) is not None

    def xac_thuc_dong_hang(self, cac_dong: list) -> bool:
        if not cac_dong:
            return False
        for dong in cac_dong:
            if dong.so_luong <= 0 or dong.don_gia <= 0:
                return False
        return True

    def xac_thuc_truoc_xac_nhan(self, phieu: Phieu) -> bool:
        if phieu.trang_thai != TrangThaiPhieu.MOI:
            return False
        return self.xac_thuc_dong_hang(phieu.cac_dong)

    def xac_thuc_so_luong_xuat(self, ma_san_pham: str, so_luong: int) -> bool:
        muc_ton = self.kho_ton_kho.lay_muc_ton(ma_san_pham)
        if muc_ton is None:
            return False
        return muc_ton.so_luong_kha_dung() >= so_luong


class TrinhTaoPhieu:
    """Creator cho phiếu nhập/xuất"""
    
    def __init__(self, kho_phieu_nhap: KhoPhieuNhap, kho_phieu_xuat: KhoPhieuXuat, 
                 validator: TrinhXacThucPhieu):
        self.kho_phieu_nhap = kho_phieu_nhap
        self.kho_phieu_xuat = kho_phieu_xuat
        self.validator = validator

    def tao_phieu_nhap(self, ma_nha_cung_cap: str, cac_dong_data: list[dict], ghi_chu: str = None) -> PhieuNhap:
        if not self.validator.xac_thuc_nha_cung_cap(ma_nha_cung_cap):
            raise ValueError("Nhà cung cấp không tồn tại")
        
        # Validate từng sản phẩm
        for data in cac_dong_data:
            if not self.validator.xac_thuc_san_pham(data['ma_san_pham']):
                raise ValueError(f"Sản phẩm {data['ma_san_pham']} không tồn tại")
        
        ncc = self.validator.kho_nha_cung_cap.lay(ma_nha_cung_cap)
        ma_phieu = f"PN{datetime.datetime.now().strftime('%Y%m%d%H%M%S')}"
        
        phieu = PhieuNhap(
            ma=ma_phieu,
            trang_thai=TrangThaiPhieu.MOI,
            ngay_tao=datetime.datetime.now(),
            nguoi_tao="User",
            nha_cung_cap=ncc,
            ghi_chu=ghi_chu
        )
        
        # Thêm các dòng phiếu
        for data in cac_dong_data:
            sp = self.validator.kho_san_pham.lay(data['ma_san_pham'])
            dong = DongPhieu(sp, data['so_luong'], data['don_gia'])
            phieu.them_dong(dong)
        
        # Lưu vào kho
        self.kho_phieu_nhap.them({
            "ma": phieu.ma,
            "trang_thai": phieu.trang_thai,
            "ngay_tao": phieu.ngay_tao,
            "nguoi_tao": phieu.nguoi_tao,
            "ma_nha_cung_cap": ma_nha_cung_cap,
            "ghi_chu": ghi_chu or "",
            "chi_tiet": cac_dong_data
        })
        
        return phieu

    def tao_phieu_xuat(self, ma_khach_hang: str, cac_dong_data: list[dict], ghi_chu: str = None) -> PhieuXuat:
        if not self.validator.xac_thuc_khach_hang(ma_khach_hang):
            raise ValueError("Khách hàng không tồn tại")
        
        # Validate từng sản phẩm và số lượng
        for data in cac_dong_data:
            if not self.validator.xac_thuc_san_pham(data['ma_san_pham']):
                raise ValueError(f"Sản phẩm {data['ma_san_pham']} không tồn tại")
            if not self.validator.xac_thuc_so_luong_xuat(data['ma_san_pham'], data['so_luong']):
                raise ValueError(f"Số lượng xuất cho {data['ma_san_pham']} không đủ")
        
        kh = self.validator.kho_khach_hang.lay(ma_khach_hang)
        ma_phieu = f"PX{datetime.datetime.now().strftime('%Y%m%d%H%M%S')}"
        
        phieu = PhieuXuat(
            ma=ma_phieu,
            trang_thai=TrangThaiPhieu.MOI,
            ngay_tao=datetime.datetime.now(),
            nguoi_tao="User",
            khach_hang=kh,
            ghi_chu=ghi_chu
        )
        
        # Thêm các dòng phiếu
        for data in cac_dong_data:
            sp = self.validator.kho_san_pham.lay(data['ma_san_pham'])
            dong = DongPhieu(sp, data['so_luong'], data['don_gia'])
            phieu.them_dong(dong)
        
        # Lưu vào kho
        self.kho_phieu_xuat.them({
            "ma": phieu.ma,
            "trang_thai": phieu.trang_thai,
            "ngay_tao": phieu.ngay_tao,
            "nguoi_tao": phieu.nguoi_tao,
            "ma_khach_hang": ma_khach_hang,
            "ghi_chu": ghi_chu or "",
            "chi_tiet": cac_dong_data
        })
        
        return phieu

class TrinhQuanLyLuongPhieu:
    def __init__(
        self,
        kho_phieu_nhap: KhoPhieuNhap,
        kho_phieu_xuat: KhoPhieuXuat,
        inventory_service: DichVuTonKho,
        transaction_repo: KhoGiaoDich,
        validator: TrinhXacThucPhieu,
    ):
        self.kho_phieu_nhap = kho_phieu_nhap
        self.kho_phieu_xuat = kho_phieu_xuat
        self.inventory = inventory_service
        self.transactions = transaction_repo
        self.validator = validator

    def _ghi_bien_dong_kho(self, phieu: Phieu, dong: DongPhieu, loai: str):
        sp = dong.san_pham
        info = self.inventory.lay_ton(sp.ma)
        ton_truoc = info["ton_hien_tai"]
        thay_doi = dong.so_luong if loai in ("PhieuNhap", "HuyXuat") else -dong.so_luong
        ton_sau = ton_truoc + thay_doi

        self.transactions.them({
            "ma_phieu": phieu.ma,
            "ma_san_pham": sp.ma,
            "thay_doi_so_luong": thay_doi,
            "ton_truoc": ton_truoc,
            "ton_sau": ton_sau,
            "loai": loai,
            "thoi_diem": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        })

    def xac_nhan_phieu_nhap(self, ma_phieu: str):
        phieu = self.kho_phieu_nhap.lay(ma_phieu)
        if not phieu or not isinstance(phieu, PhieuNhap):
            raise ValueError("Không phải phiếu nhập")
        if not self.validator.xac_thuc_truoc_xac_nhan(phieu):
            raise ValueError("Xác thực thất bại")

        for dong in phieu.cac_dong:
            self.inventory.tang_ton(dong.san_pham.ma, dong.so_luong)
            self._ghi_bien_dong_kho(phieu, dong, "PhieuNhap")

        phieu.trang_thai = TrangThaiPhieu.DA_DUYET
        self.kho_phieu_nhap.cap_nhat(ma_phieu, trang_thai=TrangThaiPhieu.DA_DUYET)

    def xac_nhan_phieu_xuat(self, ma_phieu: str):
        phieu = self.kho_phieu_xuat.lay(ma_phieu)
        if not phieu or not isinstance(phieu, PhieuXuat):
            raise ValueError("Không phải phiếu xuất")
        if not self.validator.xac_thuc_truoc_xac_nhan(phieu):
            raise ValueError("Xác thực thất bại")

        for dong in phieu.cac_dong:
            if not self.validator.xac_thuc_so_luong_xuat(dong.san_pham.ma, dong.so_luong):
                raise ValueError(f"Số lượng xuất không đủ cho {dong.san_pham.ma}")

        for dong in phieu.cac_dong:
            self.inventory.giam_ton(dong.san_pham.ma, dong.so_luong)
            self._ghi_bien_dong_kho(phieu, dong, "PhieuXuat")

        phieu.trang_thai = TrangThaiPhieu.DA_DUYET
        self.kho_phieu_xuat.cap_nhat(ma_phieu, trang_thai=TrangThaiPhieu.DA_DUYET)

    def hoan_thanh_phieu_nhap(self, ma_phieu: str):
        phieu = self.kho_phieu_nhap.lay(ma_phieu)
        if not phieu or not isinstance(phieu, PhieuNhap):
            raise ValueError("Không phải phiếu nhập")
        if phieu.trang_thai != TrangThaiPhieu.DA_DUYET:
            raise ValueError("Phiếu chưa được duyệt")
        phieu.trang_thai = TrangThaiPhieu.HOAN_THANH
        self.kho_phieu_nhap.cap_nhat(ma_phieu, trang_thai=TrangThaiPhieu.HOAN_THANH)

    def hoan_thanh_phieu_xuat(self, ma_phieu: str):
        phieu = self.kho_phieu_xuat.lay(ma_phieu)
        if not phieu or not isinstance(phieu, PhieuXuat):
            raise ValueError("Không phải phiếu xuất")
        if phieu.trang_thai != TrangThaiPhieu.DA_DUYET:
            raise ValueError("Phiếu chưa được duyệt")
        phieu.trang_thai = TrangThaiPhieu.HOAN_THANH
        self.kho_phieu_xuat.cap_nhat(ma_phieu, trang_thai=TrangThaiPhieu.HOAN_THANH)

    def huy_phieu_nhap(self, ma_phieu: str):
        phieu = self.kho_phieu_nhap.lay(ma_phieu)
        if not phieu or not isinstance(phieu, PhieuNhap):
            raise ValueError("Không phải phiếu nhập")
        if phieu.trang_thai == TrangThaiPhieu.HOAN_THANH:
            raise ValueError("Không thể hủy phiếu đã hoàn thành")

        if phieu.trang_thai == TrangThaiPhieu.DA_DUYET:
            for dong in phieu.cac_dong:
                self.inventory.giam_ton(dong.san_pham.ma, dong.so_luong)
                self._ghi_bien_dong_kho(phieu, dong, "HuyNhap")

        phieu.trang_thai = TrangThaiPhieu.HUY
        self.kho_phieu_nhap.cap_nhat(ma_phieu, trang_thai=TrangThaiPhieu.HUY)

    def huy_phieu_xuat(self, ma_phieu: str):
        phieu = self.kho_phieu_xuat.lay(ma_phieu)
        if not phieu or not isinstance(phieu, PhieuXuat):
            raise ValueError("Không phải phiếu xuất")
        if phieu.trang_thai == TrangThaiPhieu.HOAN_THANH:
            raise ValueError("Không thể hủy phiếu đã hoàn thành")

        if phieu.trang_thai == TrangThaiPhieu.DA_DUYET:
            for dong in phieu.cac_dong:
                self.inventory.tang_ton(dong.san_pham.ma, dong.so_luong)
                self._ghi_bien_dong_kho(phieu, dong, "HuyXuat")

        phieu.trang_thai = TrangThaiPhieu.HUY
        self.kho_phieu_xuat.cap_nhat(ma_phieu, trang_thai=TrangThaiPhieu.HUY)