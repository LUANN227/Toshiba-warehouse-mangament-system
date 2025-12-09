# cli_bao_cao.py
from tabulate import tabulate
from datetime import datetime

class CLIBaoCao:
    def __init__(self, report_service, inventory_service, receipt_service):
        """
        Khởi tạo menu báo cáo với các dependencies cần thiết.
        Theo tài liệu: nhận report_service, inventory_service, receipt_service.
        """
        self.report_service = report_service
        self.inventory_service = inventory_service
        self.receipt_service = receipt_service

    def run(self):
        """
        Vòng lặp chính của menu thống kê báo cáo.
        """
        while True:
            print("\n--- THỐNG KÊ & BÁO CÁO ---")
            print("1. Báo cáo tồn kho hiện tại")
            print("2. Thống kê tổng nhập - xuất")
            print("3. Lịch sử giao dịch sản phẩm")
            print("4. Cảnh báo hàng tồn kho thấp")
            print("0. Quay lại menu chính")

            choice = input("Mời chọn chức năng (0-4): ").strip()

            if choice == '1':
                self.bao_cao_ton_kho()
            elif choice == '2':
                self.bao_cao_nhap_xuat()
            elif choice == '3':
                self.lich_su_san_pham()
            elif choice == '4':
                self.canh_bao_ton_thap()
            elif choice == '0':
                print("Đang quay lại menu chính...")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng thử lại.")

    def bao_cao_ton_kho(self):
        """
        Hiển thị danh sách tồn kho hiện tại.
        """
        print("\n--- BÁO CÁO TỒN KHO ---")
        try:
            # Gọi service để lấy dữ liệu (giả định service trả về list các dict hoặc object)
            data = self.report_service.lay_ton_hien_tai()

            if not data:
                print("Kho đang trống hoặc không có dữ liệu.")
                return

            # Chuẩn bị dữ liệu cho tabulate
            # Giả sử data là list các dict: [{'ma_sp': 'SP01', 'ten_sp': 'Tivi', 'so_luong': 10, ...}]
            headers = ["Mã SP", "Tên Sản Phẩm", "Số Lượng Tồn", "Đơn Vị"]
            table = [[item['ma_sp'], item['ten_sp'], item['so_luong'], item['don_vi']] for item in data]

            print(tabulate(table, headers=headers, tablefmt="grid"))

        except Exception as e:
            print(f"Lỗi khi tải báo cáo tồn kho: {e}")

    def bao_cao_nhap_xuat(self):
        """
        Thống kê tổng nhập xuất trong khoảng thời gian.
        """
        print("\n--- THỐNG KÊ TỔNG NHẬP - XUẤT ---")
        try:
            tu_ngay = input("Từ ngày (dd/mm/yyyy): ").strip()
            den_ngay = input("Đến ngày (dd/mm/yyyy): ").strip()

            # Validate cơ bản format ngày tháng (nếu cần thiết)
            # datetime.strptime(tu_ngay, "%d/%m/%Y") ...

            # Gọi service
            stats = self.report_service.tong_nhap_xuat(tu_ngay, den_ngay)

            # Hiển thị kết quả
            print(f"\nKết quả thống kê từ {tu_ngay} đến {den_ngay}:")
            result_table = [
                ["Tổng số phiếu nhập", stats.get('so_phieu_nhap', 0)],
                ["Tổng tiền nhập", f"{stats.get('tong_tien_nhap', 0):,} VND"],
                ["Tổng số phiếu xuất", stats.get('so_phieu_xuat', 0)],
                ["Tổng tiền xuất", f"{stats.get('tong_tien_xuat', 0):,} VND"]
            ]
            print(tabulate(result_table, tablefmt="fancy_grid"))

        except Exception as e:
            print(f"Lỗi khi thống kê: {e}")

    def lich_su_san_pham(self):
        """
        Xem lịch sử nhập xuất của một sản phẩm cụ thể.
        """
        print("\n--- LỊCH SỬ SẢN PHẨM ---")
        ma_sp = input("Nhập mã sản phẩm cần xem: ").strip().upper()
        if not ma_sp:
            print("Mã sản phẩm không được để trống.")
            return

        try:
            history = self.report_service.lich_su_san_pham(ma_sp)

            if not history:
                print(f"Không tìm thấy lịch sử nào cho sản phẩm {ma_sp}.")
                return

            headers = ["Ngày", "Loại Phiếu", "Mã Phiếu", "Số Lượng", "Đối Tác"]
            # Giả định cấu trúc trả về từ service
            table = [[h['ngay'], h['loai_phieu'], h['ma_phieu'], h['so_luong'], h['doi_tac']] for h in history]

            print(f"Lịch sử giao dịch của {ma_sp}:")
            print(tabulate(table, headers=headers, tablefmt="grid"))

        except Exception as e:
            print(f"Lỗi khi lấy lịch sử: {e}")

    def canh_bao_ton_thap(self):
        """
        Cảnh báo các sản phẩm có số lượng dưới ngưỡng an toàn.
        """
        print("\n--- CẢNH BÁO TỒN KHO THẤP ---")
        try:
            nguong_str = input("Nhập ngưỡng cảnh báo (mặc định 10): ").strip()
            nguong = int(nguong_str) if nguong_str.isdigit() else 10

            low_stock_items = self.report_service.ton_thap(nguong)

            if not low_stock_items:
                print(f"Tuyệt vời! Không có sản phẩm nào dưới mức {nguong}.")
                return

            headers = ["Mã SP", "Tên Sản Phẩm", "Tồn Hiện Tại", "Ngưỡng"]
            table = [[item['ma_sp'], item['ten_sp'], item['so_luong'], nguong] for item in low_stock_items]

            print(f"Danh sách sản phẩm có số lượng < {nguong}:")
            print(tabulate(table, headers=headers, tablefmt="grid"))

        except Exception as e:
            print(f"Lỗi hệ thống: {e}")
