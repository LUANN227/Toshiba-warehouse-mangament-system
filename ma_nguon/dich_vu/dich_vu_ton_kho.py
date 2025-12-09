from kho_du_lieu import KhoTonKho, KhoSanPham
from thuc_the import MucTonKho

class DichVuTonKho:
    def __init__(self, inventory_repo: KhoTonKho, product_repo: KhoSanPham):
        self.inventory_repo = inventory_repo
        self.product_repo = product_repo

    def _lay_muc_ton(self, ma_san_pham: str) -> MucTonKho:
        muc_ton = self.inventory_repo.lay_muc_ton(ma_san_pham)
        if muc_ton is None:
            sp = self.product_repo.lay(ma_san_pham)
            if not sp:
                raise ValueError(f"Sản phẩm với mã {ma_san_pham} không tồn tại.")
            self.inventory_repo.them({
                "ma_san_pham": ma_san_pham,
                "so_luong": 0,
                "so_luong_giu_cho": 0
            })
            muc_ton = self.inventory_repo.lay_muc_ton(ma_san_pham)
        return muc_ton

    def _cap_nhat(self, muc_ton: MucTonKho):
        self.inventory_repo.cap_nhat({
            "ma_san_pham": muc_ton.san_pham.ma,
            "so_luong": muc_ton.so_luong,
            "so_luong_giu_cho": muc_ton.so_luong_giu_cho
        })

    def lay_ton(self, ma_san_pham: str) -> dict:
        muc_ton = self._lay_muc_ton(ma_san_pham)
        kha_dung = muc_ton.so_luong - muc_ton.so_luong_giu_cho
        return {
            "ma_san_pham": ma_san_pham,
            "ton_hien_tai": muc_ton.so_luong,
            "giu_cho": muc_ton.so_luong_giu_cho,
            "kha_dung": max(kha_dung, 0)
        }

    def tang_ton(self, ma_san_pham: str, so_luong: int):
        if so_luong <= 0:
            raise ValueError("Số lượng tăng phải > 0")
        muc_ton = self._lay_muc_ton(ma_san_pham)
        muc_ton.so_luong += so_luong
        self._cap_nhat(muc_ton)

    def giam_ton(self, ma_san_pham: str, so_luong: int):
        if so_luong <= 0:
            raise ValueError("Số lượng giảm phải > 0")
        muc_ton = self._lay_muc_ton(ma_san_pham)
        kha_dung = muc_ton.so_luong - muc_ton.so_luong_giu_cho
        if kha_dung < so_luong:
            raise ValueError(f"Không đủ hàng khả dụng. Yêu cầu: {so_luong}, Khả dụng: {kha_dung}")
        muc_ton.so_luong -= so_luong
        self._cap_nhat(muc_ton)

    def giu_cho(self, ma_san_pham: str, so_luong: int):
        if so_luong <= 0:
            raise ValueError("Số lượng giữ chỗ phải > 0")
        muc_ton = self._lay_muc_ton(ma_san_pham)
        kha_dung = muc_ton.so_luong - muc_ton.so_luong_giu_cho
        if kha_dung < so_luong:
            raise ValueError(f"Không đủ hàng để giữ chỗ. Yêu cầu giữ: {so_luong}, Khả dụng hiện tại: {kha_dung}")
        muc_ton.so_luong_giu_cho += so_luong
        self._cap_nhat(muc_ton)

    def giai_phong(self, ma_san_pham: str, so_luong: int):
        if so_luong <= 0:
            raise ValueError("Số lượng giải phóng phải > 0")
        muc_ton = self._lay_muc_ton(ma_san_pham)
        if muc_ton.so_luong_giu_cho < so_luong:
            raise ValueError(f"Không thể giải phóng {so_luong} vì chỉ đang giữ chỗ {muc_ton.so_luong_giu_cho}")
        muc_ton.so_luong_giu_cho -= so_luong
        self._cap_nhat(muc_ton)