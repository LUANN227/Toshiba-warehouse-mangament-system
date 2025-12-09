# services/dich_vu_san_pham.py
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from thuc_the import SanPham
from kho_du_lieu import KhoSanPham  # repo Excel sản phẩm


class DichVuSanPham:
    """Service bao bọc KhoSanPham cho CLI danh mục."""

    def __init__(self, repo: KhoSanPham | None = None):
        self.repo = repo or KhoSanPham()

    # ==== API cho CatalogManagerCLI ====

    def lay(self, ma: str) -> SanPham | None:
        """Lấy 1 sản phẩm theo mã, hoặc None nếu không có."""
        return self.repo.lay(ma)

    def laytatca(self) -> list[SanPham]:
        """Lấy toàn bộ danh sách sản phẩm."""
        return self.repo.lay_tat_ca()

    def them(self, ma: str, ten: str, danh_muc: str, don_vi: str) -> None:
        """Thêm sản phẩm mới."""
        sp = SanPham(ma, ten, danh_muc, don_vi)
        self.repo.them(sp)

    def capnhat(self, ma: str, **fields) -> None:
        """Cập nhật các trường: ten, danh_muc, don_vi."""
        self.repo.cap_nhat(ma, **fields)

    def xoa(self, ma: str) -> None:
        """Xóa sản phẩm theo mã."""
        self.repo.xoa(ma)
