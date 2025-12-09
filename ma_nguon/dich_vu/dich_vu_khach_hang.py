# services/dich_vu_khach_hang.py
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from thuc_the import KhachHang
from kho_du_lieu import KhoKhachHang  # repo Excel KH


class DichVuKhachHang:
    """Service bao bọc KhoKhachHang cho CLI danh mục."""

    def __init__(self, repo: KhoKhachHang | None = None):
        self.repo = repo or KhoKhachHang()

    def lay(self, ma: str) -> KhachHang | None:
        """Lấy 1 khách hàng theo mã."""
        return self.repo.lay(ma)

    def laytatca(self) -> list[KhachHang]:
        """Lấy toàn bộ khách hàng."""
        return self.repo.lay_tat_ca()

    def them(self, ma: str, ten: str, lien_he: str) -> None:
        """Thêm khách hàng mới."""
        kh = KhachHang(ma, ten, lien_he)
        self.repo.them(kh)

    def capnhat(self, ma: str, **fields) -> None:
        """Cập nhật các trường: ten, lien_he."""
        self.repo.cap_nhat(ma, **fields)

    def xoa(self, ma: str) -> None:
        """Xóa khách hàng theo mã."""
        self.repo.xoa(ma)
