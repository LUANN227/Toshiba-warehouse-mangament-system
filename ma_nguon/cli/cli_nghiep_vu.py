# cli_nghiep_vu.py
# CLI quản lý nghiệp vụ kho: Nhập/Xuất hàng

from dich_vu import DichVuPhieu
from dich_vu import DichVuSanPham


class CLIQuanLyNghiepVu:
    def __init__(self, receipt_service: DichVuPhieu, product_service: DichVuSanPham):
        self.receipt_service = receipt_service
        self.product_service = product_service

    def run(self):
        while True:
            print("\n" + "=" * 50)
            print("--- NGHIỆP VỤ KHO ---")
            print("=" * 50)
            print("1. Tạo phiếu nhập")
            print("2. Tạo phiếu xuất")
            print("3. Tìm kiếm sản phẩm")
            print("4. Danh sách phiếu đã tạo")
            print("0. Quay lại")
            print("-" * 50)
            chon = input("Chọn: ").strip()
            
            if chon == '1':
                self.tao_phieu_nhap()
            elif chon == '2':
                self.tao_phieu_xuat()
            elif chon == '3':
                self.tim_kiem_san_pham()
            elif chon == '4':
                self.danh_sach_phieu()
            elif chon == '0':
                break
            else:
                print("❌ Lựa chọn không hợp lệ!")

    def tao_phieu_nhap(self):
        print("\n--- TẠO PHIẾU NHẬP ---")
        ma_ncc = input("Nhập mã NCC: ").strip()
        cac_dong_data = self._nhap_cac_dong_phieu()
        
        if not cac_dong_data:
            print("❌ Chưa có dòng phiếu nào!")
            return
            
        try:
            phieu = self.receipt_service.tao_phieu_nhap(ma_ncc, cac_dong_data)
            print(f"✅ Phiếu nhập {phieu.ma} được tạo thành công!")
        except ValueError as e:
            print(f"❌ Lỗi: {e}")
        input("Nhấn Enter để tiếp tục...")

    def tao_phieu_xuat(self):
        print("\n--- TẠO PHIẾU XUẤT ---")
        ma_kh = input("Nhập mã KH: ").strip()
        cac_dong_data = self._nhap_cac_dong_phieu()
        
        if not cac_dong_data:
            print("❌ Chưa có dòng phiếu nào!")
            return
            
        try:
            phieu = self.receipt_service.tao_phieu_xuat(ma_kh, cac_dong_data)
            print(f"✅ Phiếu xuất {phieu.ma} được tạo thành công!")
        except ValueError as e:
            print(f"❌ Lỗi: {e}")
        input("Nhấn Enter để tiếp tục...")

    def _nhap_cac_dong_phieu(self) -> list[dict]:
        cac_dong = []
        print("Nhập các dòng phiếu (mã SP, SL, đơn giá):")
        print("Nhập 'done' để kết thúc")
        
        while True:
            inp = input("→ ").strip()
            if inp.lower() == 'done':
                break
            parts = inp.split(',')
            if len(parts) != 3:
                print("❌ Định dạng không đúng! Nhập: mã SP, số lượng, đơn giá")
                continue
            ma_sp, sl, dg = parts[0].strip(), parts[1].strip(), parts[2].strip()
            try:
                cac_dong.append({
                    'ma_san_pham': ma_sp, 
                    'so_luong': int(sl), 
                    'don_gia': float(dg)
                })
                print(f"  ✓ Đã thêm: {ma_sp} x {sl} @ {dg}")
            except ValueError:
                print("❌ Số liệu không hợp lệ! Thử lại.")
        return cac_dong

    def tim_kiem_san_pham(self):
        print("\n--- TÌM KIẾM SẢN PHẨM ---")
        print("1. Theo tên")
        print("2. Xem tất cả")
        chon = input("Chọn: ").strip()
        
        if chon == '1':
            tu_khoa = input("Nhập từ khóa: ").strip().lower()
            ds = self.product_service.laytatca()
            ket_qua = [sp for sp in ds if tu_khoa in sp.ten.lower()]
        elif chon == '2':
            ket_qua = self.product_service.laytatca()
        else:
            print("❌ Lựa chọn không hợp lệ!")
            return
        
        if ket_qua:
            print(f"\n📋 Tìm thấy {len(ket_qua)} sản phẩm:")
            for sp in ket_qua:
                print(f"  - {sp.ma}: {sp.ten} ({sp.don_vi})")
        else:
            print("⚠️ Không tìm thấy sản phẩm nào.")
        input("Nhấn Enter để tiếp tục...")

    def danh_sach_phieu(self):
        print("---- DANH SÁCH PHIẾU ----")
        try:
            phieu_list = self.receipt_service.lay_tat_ca()

            if not phieu_list:
                print("⚠️ Chưa có phiếu nào.")
            else:
                print(f"📄 Tổng số: {len(phieu_list)} phiếu\n")
                print(f"{'Mã':<10} {'Loại':<12} {'Ngày tạo':<20} {'Người tạo':<15} {'Tiền':<12} {'Đối tác':<25}")
                print("-" * 95)
                for phieu in phieu_list:
                    ma = phieu.ma
                    loai = phieu.loai_phieu
                    ngay = phieu.ngay_tao.strftime("%Y-%m-%d %H:%M:%S")
                    nguoi = phieu.nguoi_tao
                    tien = f"{phieu.tinh_tong_tien():,.0f}"
                    doi_tac = phieu.doi_tac.ten if phieu.doi_tac else "?"
                    print(f"{ma:<10} {loai:<12} {ngay:<20} {nguoi:<15} {tien:<12} {doi_tac:<25}")
        except Exception as e:
            print(f"❌ Lỗi: {e}")
        input("\nNhấn Enter để tiếp tục...")