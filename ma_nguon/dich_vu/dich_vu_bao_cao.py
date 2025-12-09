# dich_vu_bao_cao.py
# Service báo cáo thống kê cho hệ thống kho

from datetime import datetime
from kho_du_lieu import KhoTonKho, KhoPhieuNhap, KhoPhieuXuat, KhoSanPham


class DichVuBaoCao:
    """Service xử lý các báo cáo thống kê"""
    
    def __init__(self, kho_ton_kho: KhoTonKho, kho_phieu_nhap: KhoPhieuNhap, 
                 kho_phieu_xuat: KhoPhieuXuat, kho_san_pham: KhoSanPham):
        self.kho_ton_kho = kho_ton_kho
        self.kho_phieu_nhap = kho_phieu_nhap
        self.kho_phieu_xuat = kho_phieu_xuat
        self.kho_san_pham = kho_san_pham

    def lay_ton_hien_tai(self) -> list[dict]:
        """Lấy danh sách tồn kho hiện tại"""
        result = []
        ds_ton = self.kho_ton_kho.lay_tat_ca()
        
        for muc_ton in ds_ton:
            result.append({
                'ma_sp': muc_ton.san_pham.ma,
                'ten_sp': muc_ton.san_pham.ten,
                'so_luong': muc_ton.so_luong,
                'don_vi': muc_ton.san_pham.don_vi
            })
        
        return result

    def tong_nhap_xuat(self, tu_ngay: str, den_ngay: str) -> dict:
        """Thống kê tổng nhập xuất trong khoảng thời gian"""
        try:
            # Parse ngày
            start = datetime.strptime(tu_ngay, "%d/%m/%Y")
            end = datetime.strptime(den_ngay, "%d/%m/%Y")
        except ValueError:
            # Nếu parse lỗi, lấy tất cả
            start = datetime.min
            end = datetime.max
        
        # Thống kê phiếu nhập
        ds_nhap = self.kho_phieu_nhap.lay_tat_ca()
        phieu_nhap_trong_khoang = [p for p in ds_nhap if start <= p.ngay_tao <= end]
        so_phieu_nhap = len(phieu_nhap_trong_khoang)
        tong_tien_nhap = sum(p.tong_thanh_tien() for p in phieu_nhap_trong_khoang)
        
        # Thống kê phiếu xuất
        ds_xuat = self.kho_phieu_xuat.lay_tat_ca()
        phieu_xuat_trong_khoang = [p for p in ds_xuat if start <= p.ngay_tao <= end]
        so_phieu_xuat = len(phieu_xuat_trong_khoang)
        tong_tien_xuat = sum(p.tong_thanh_tien() for p in phieu_xuat_trong_khoang)
        
        return {
            'so_phieu_nhap': so_phieu_nhap,
            'tong_tien_nhap': tong_tien_nhap,
            'so_phieu_xuat': so_phieu_xuat,
            'tong_tien_xuat': tong_tien_xuat
        }

    def lich_su_san_pham(self, ma_sp: str) -> list[dict]:
        """Lấy lịch sử giao dịch của một sản phẩm"""
        result = []
        
        # Lịch sử từ phiếu nhập
        ds_nhap = self.kho_phieu_nhap.lay_tat_ca()
        for phieu in ds_nhap:
            for dong in phieu.cac_dong:
                if dong.san_pham.ma.upper() == ma_sp.upper():
                    result.append({
                        'ngay': phieu.ngay_tao.strftime("%d/%m/%Y"),
                        'loai_phieu': 'Nhập',
                        'ma_phieu': phieu.ma,
                        'so_luong': dong.so_luong,
                        'doi_tac': phieu.doi_tac.ten if phieu.doi_tac else 'N/A'
                    })
        
        # Lịch sử từ phiếu xuất
        ds_xuat = self.kho_phieu_xuat.lay_tat_ca()
        for phieu in ds_xuat:
            for dong in phieu.cac_dong:
                if dong.san_pham.ma.upper() == ma_sp.upper():
                    result.append({
                        'ngay': phieu.ngay_tao.strftime("%d/%m/%Y"),
                        'loai_phieu': 'Xuất',
                        'ma_phieu': phieu.ma,
                        'so_luong': dong.so_luong,
                        'doi_tac': phieu.doi_tac.ten if phieu.doi_tac else 'N/A'
                    })
        
        # Sắp xếp theo ngày
        result.sort(key=lambda x: datetime.strptime(x['ngay'], "%d/%m/%Y"), reverse=True)
        
        return result

    def ton_thap(self, nguong: int = 10) -> list[dict]:
        """Lấy danh sách sản phẩm có tồn kho thấp"""
        result = []
        ds_ton = self.kho_ton_kho.lay_tat_ca()
        
        for muc_ton in ds_ton:
            if muc_ton.so_luong < nguong:
                result.append({
                    'ma_sp': muc_ton.san_pham.ma,
                    'ten_sp': muc_ton.san_pham.ten,
                    'so_luong': muc_ton.so_luong
                })
        
        return result
