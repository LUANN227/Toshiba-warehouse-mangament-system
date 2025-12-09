# services/dich_vu_nha_cung_cap.py
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from thuc_the import NhaCungCap
from kho_du_lieu import KhoNhaCungCap  # repo Excel NCC


class DichVuNhaCungCap:
    """Service bao bọc KhoNhaCungCap cho CLI danh mục."""

    def __init__(self, repo: KhoNhaCungCap | None = None):
        self.repo = repo or KhoNhaCungCap()

    def lay(self, ma: str) -> NhaCungCap | None:
        """Lấy 1 NCC theo mã."""
        return self.repo.lay(ma)

    def laytatca(self) -> list[NhaCungCap]:
        """Lấy toàn bộ NCC."""
        return self.repo.lay_tat_ca()

    def them(self, ma: str, ten: str, lien_he: str) -> None:
        """Thêm NCC mới."""
        ncc = NhaCungCap(ma, ten, lien_he)
        self.repo.them(ncc)

    def capnhat(self, ma: str, **fields) -> None:
        """Cập nhật các trường: ten, lien_he."""
        self.repo.cap_nhat(ma, **fields)

    def xoa(self, ma: str) -> None:
        """Xóa NCC theo mã."""
        self.repo.xoa(ma)
