# cli_quan_ly_danh_muc.py
import csv
import os
from tabulate import tabulate

# Import services từ package services/
from dich_vu import DichVuSanPham, DichVuKhachHang, DichVuNhaCungCap


class CLIQuanLyDanhMuc:
    """CLI quản lý danh mục: Sản phẩm, Nhà cung cấp, Khách hàng"""
    
    def __init__(self, productservice: DichVuSanPham, supplierservice: DichVuNhaCungCap, 
                 customerservice: DichVuKhachHang):
        self.productservice = productservice
        self.supplierservice = supplierservice
        self.customerservice = customerservice
    
    def run(self):
        """Menu chính quản lý danh mục"""
        while True:
            try:
                print("\n" + "="*50)
                print("--- QUẢN LÝ DANH MỤC ---")
                print("="*50)
                print("1. Quản lý sản phẩm")
                print("2. Quản lý nhà cung cấp")
                print("3. Quản lý khách hàng")
                print("4. Import/Export CSV")
                print("0. Quay lại")
                print("="*50)
                
                choice = input("Chọn chức năng: ").strip()
                
                if choice == '1':
                    self.quanlysanpham()
                elif choice == '2':
                    self.quanlynhacungcap()
                elif choice == '3':
                    self.quanlykhachhang()
                elif choice == '4':
                    self.quanlycsv()
                elif choice == '0':
                    print("Quay lại menu chính...")
                    break
                else:
                    print("❌ Lựa chọn không hợp lệ!")
                    
            except Exception as e:
                print(f"❌ Lỗi: {e}")
                continue
    
    # ==================== QUẢN LÝ SẢN PHẨM ====================
    
    def quanlysanpham(self):
        """Menu quản lý sản phẩm"""
        while True:
            try:
                print("\n" + "-"*50)
                print("--- QUẢN LÝ SẢN PHẨM ---")
                print("-"*50)
                print("a. Thêm sản phẩm")
                print("b. Cập nhật sản phẩm")
                print("c. Xóa sản phẩm")
                print("d. Danh sách sản phẩm")
                print("e. Quay lại")
                print("-"*50)
                
                choice = input("Chọn: ").strip().lower()
                
                if choice == 'a':
                    self.themsanpham()
                elif choice == 'b':
                    self.capnhatsanpham()
                elif choice == 'c':
                    self.xoasanpham()
                elif choice == 'd':
                    self.danhsachsanpham()
                elif choice == 'e':
                    break
                else:
                    print("❌ Lựa chọn không hợp lệ!")
                    
            except Exception as e:
                print(f"❌ Lỗi: {e}")
                continue
    
    def themsanpham(self):
        """Thêm sản phẩm mới"""
        try:
            print("\n--- THÊM SẢN PHẨM MỚI ---")
            
            ma = self.input_str("Mã sản phẩm: ")
            
            # Kiểm tra trùng mã
            if self.productservice.lay(ma):
                print(f"❌ Mã sản phẩm '{ma}' đã tồn tại!")
                return
            
            ten = self.input_str("Tên sản phẩm: ")
            danh_muc = self.input_str("Danh mục: ")
            don_vi = self.input_str("Đơn vị (kg/cái/hộp...): ")
            
            # Gọi service để thêm
            self.productservice.them(ma, ten, danh_muc, don_vi)
            print(f"✅ Đã thêm sản phẩm '{ten}' thành công!")
            
        except Exception as e:
            print(f"❌ Lỗi khi thêm sản phẩm: {e}")
    
    def capnhatsanpham(self):
        """Cập nhật thông tin sản phẩm"""
        try:
            print("\n--- CẬP NHẬT SẢN PHẨM ---")
            
            ma = self.input_str("Mã sản phẩm cần cập nhật: ")
            
            # Kiểm tra tồn tại
            sp = self.productservice.lay(ma)
            if not sp:
                print(f"❌ Không tìm thấy sản phẩm có mã '{ma}'!")
                return
            
            # Hiển thị thông tin hiện tại
            print(f"\nThông tin hiện tại:")
            print(f"  Tên: {sp.ten}")
            print(f"  Danh mục: {sp.danh_muc}")
            print(f"  Đơn vị: {sp.don_vi}")
            print("\n(Nhấn Enter để giữ nguyên giá trị)")
            
            # Nhập thông tin mới
            fields = {}
            
            ten_moi = input(f"Tên mới [{sp.ten}]: ").strip()
            if ten_moi:
                fields['ten'] = ten_moi
            
            danh_muc_moi = input(f"Danh mục mới [{sp.danh_muc}]: ").strip()
            if danh_muc_moi:
                fields['danh_muc'] = danh_muc_moi
            
            don_vi_moi = input(f"Đơn vị mới [{sp.don_vi}]: ").strip()
            if don_vi_moi:
                fields['don_vi'] = don_vi_moi
            
            if fields:
                self.productservice.capnhat(ma, **fields)
                print(f"✅ Đã cập nhật sản phẩm '{ma}' thành công!")
            else:
                print("⚠️  Không có thay đổi nào.")
                
        except Exception as e:
            print(f"❌ Lỗi khi cập nhật: {e}")
    
    def xoasanpham(self):
        """Xóa sản phẩm"""
        try:
            print("\n--- XÓA SẢN PHẨM ---")
            
            ma = self.input_str("Mã sản phẩm cần xóa: ")
            
            # Kiểm tra tồn tại
            sp = self.productservice.lay(ma)
            if not sp:
                print(f"❌ Không tìm thấy sản phẩm có mã '{ma}'!")
                return
            
            # Xác nhận xóa
            print(f"\n⚠️  Bạn có chắc muốn xóa sản phẩm '{sp.ten}'?")
            confirm = input("Nhập 'y' để xác nhận, phím khác để hủy: ").strip().lower()
            
            if confirm == 'y':
                self.productservice.xoa(ma)
                print(f"✅ Đã xóa sản phẩm '{ma}' thành công!")
            else:
                print("❌ Đã hủy thao tác xóa.")
                
        except Exception as e:
            print(f"❌ Lỗi khi xóa: {e}")
    
    def danhsachsanpham(self):
        """Hiển thị danh sách tất cả sản phẩm"""
        try:
            print("\n--- DANH SÁCH SẢN PHẨM ---")
            
            ds = self.productservice.laytatca()
            
            if not ds:
                print("⚠️  Chưa có sản phẩm nào trong hệ thống.")
                return
            
            # Chuẩn bị dữ liệu cho bảng
            rows = []
            for p in ds:
                rows.append([p.ma, p.ten, p.danh_muc, p.don_vi])
            
            # In bảng đẹp
            headers = ["Mã SP", "Tên sản phẩm", "Danh mục", "Đơn vị"]
            print(tabulate(rows, headers=headers, tablefmt="grid"))
            print(f"\n📊 Tổng số: {len(ds)} sản phẩm")
            
        except Exception as e:
            print(f"❌ Lỗi khi hiển thị danh sách: {e}")
    
    # ==================== QUẢN LÝ NHÀ CUNG CẤP ====================
    
    def quanlynhacungcap(self):
        """Menu quản lý nhà cung cấp"""
        while True:
            try:
                print("\n" + "-"*50)
                print("--- QUẢN LÝ NHÀ CUNG CẤP ---")
                print("-"*50)
                print("a. Thêm nhà cung cấp")
                print("b. Cập nhật nhà cung cấp")
                print("c. Xóa nhà cung cấp")
                print("d. Danh sách nhà cung cấp")
                print("e. Quay lại")
                print("-"*50)
                
                choice = input("Chọn: ").strip().lower()
                
                if choice == 'a':
                    self.themnhacungcap()
                elif choice == 'b':
                    self.capnhatnhacungcap()
                elif choice == 'c':
                    self.xoanhacungcap()
                elif choice == 'd':
                    self.danhsachnhacungcap()
                elif choice == 'e':
                    break
                else:
                    print("❌ Lựa chọn không hợp lệ!")
                    
            except Exception as e:
                print(f"❌ Lỗi: {e}")
                continue
    
    def themnhacungcap(self):
        """Thêm nhà cung cấp mới"""
        try:
            print("\n--- THÊM NHÀ CUNG CẤP MỚI ---")
            
            ma = self.input_str("Mã NCC: ")
            
            # Kiểm tra trùng
            if self.supplierservice.lay(ma):
                print(f"❌ Mã NCC '{ma}' đã tồn tại!")
                return
            
            ten = self.input_str("Tên NCC: ")
            lien_he = self.input_str("Liên hệ (SĐT/Email): ")
            
            self.supplierservice.them(ma, ten, lien_he)
            print(f"✅ Đã thêm nhà cung cấp '{ten}' thành công!")
            
        except Exception as e:
            print(f"❌ Lỗi khi thêm NCC: {e}")
    
    def capnhatnhacungcap(self):
        """Cập nhật nhà cung cấp"""
        try:
            print("\n--- CẬP NHẬT NHÀ CUNG CẤP ---")
            
            ma = self.input_str("Mã NCC cần cập nhật: ")
            
            ncc = self.supplierservice.lay(ma)
            if not ncc:
                print(f"❌ Không tìm thấy NCC có mã '{ma}'!")
                return
            
            print(f"\nThông tin hiện tại:")
            print(f"  Tên: {ncc.ten}")
            print(f"  Liên hệ: {ncc.lien_he}")
            print("\n(Nhấn Enter để giữ nguyên)")
            
            fields = {}
            
            ten_moi = input(f"Tên mới [{ncc.ten}]: ").strip()
            if ten_moi:
                fields['ten'] = ten_moi
            
            lien_he_moi = input(f"Liên hệ mới [{ncc.lien_he}]: ").strip()
            if lien_he_moi:
                fields['lien_he'] = lien_he_moi
            
            if fields:
                self.supplierservice.capnhat(ma, **fields)
                print(f"✅ Đã cập nhật NCC '{ma}' thành công!")
            else:
                print("⚠️  Không có thay đổi.")
                
        except Exception as e:
            print(f"❌ Lỗi khi cập nhật: {e}")
    
    def xoanhacungcap(self):
        """Xóa nhà cung cấp"""
        try:
            print("\n--- XÓA NHÀ CUNG CẤP ---")
            
            ma = self.input_str("Mã NCC cần xóa: ")
            
            ncc = self.supplierservice.lay(ma)
            if not ncc:
                print(f"❌ Không tìm thấy NCC có mã '{ma}'!")
                return
            
            print(f"\n⚠️  Bạn có chắc muốn xóa NCC '{ncc.ten}'?")
            confirm = input("Nhập 'y' để xác nhận: ").strip().lower()
            
            if confirm == 'y':
                self.supplierservice.xoa(ma)
                print(f"✅ Đã xóa NCC '{ma}'!")
            else:
                print("❌ Đã hủy.")
                
        except Exception as e:
            print(f"❌ Lỗi khi xóa: {e}")
    
    def danhsachnhacungcap(self):
        """Danh sách nhà cung cấp"""
        try:
            print("\n--- DANH SÁCH NHÀ CUNG CẤP ---")
            
            ds = self.supplierservice.laytatca()
            
            if not ds:
                print("⚠️  Chưa có NCC nào.")
                return
            
            rows = [[ncc.ma, ncc.ten, ncc.lien_he] for ncc in ds]
            headers = ["Mã NCC", "Tên", "Liên hệ"]
            print(tabulate(rows, headers=headers, tablefmt="grid"))
            print(f"\n📊 Tổng số: {len(ds)} nhà cung cấp")
            
        except Exception as e:
            print(f"❌ Lỗi: {e}")
    
    # ==================== QUẢN LÝ KHÁCH HÀNG ====================
    
    def quanlykhachhang(self):
        """Menu quản lý khách hàng"""
        while True:
            try:
                print("\n" + "-"*50)
                print("--- QUẢN LÝ KHÁCH HÀNG ---")
                print("-"*50)
                print("a. Thêm khách hàng")
                print("b. Cập nhật khách hàng")
                print("c. Xóa khách hàng")
                print("d. Danh sách khách hàng")
                print("e. Quay lại")
                print("-"*50)
                
                choice = input("Chọn: ").strip().lower()
                
                if choice == 'a':
                    self.themkhachhang()
                elif choice == 'b':
                    self.capnhatkhachhang()
                elif choice == 'c':
                    self.xoakhachhang()
                elif choice == 'd':
                    self.danhsachkhachhang()
                elif choice == 'e':
                    break
                else:
                    print("❌ Lựa chọn không hợp lệ!")
                    
            except Exception as e:
                print(f"❌ Lỗi: {e}")
                continue
    
    def themkhachhang(self):
        """Thêm khách hàng mới"""
        try:
            print("\n--- THÊM KHÁCH HÀNG MỚI ---")
            
            ma = self.input_str("Mã KH: ")
            
            if self.customerservice.lay(ma):
                print(f"❌ Mã KH '{ma}' đã tồn tại!")
                return
            
            ten = self.input_str("Tên KH: ")
            lien_he = self.input_str("Liên hệ (SĐT/Email): ")
            
            self.customerservice.them(ma, ten, lien_he)
            print(f"✅ Đã thêm khách hàng '{ten}' thành công!")
            
        except Exception as e:
            print(f"❌ Lỗi khi thêm KH: {e}")
    
    def capnhatkhachhang(self):
        """Cập nhật khách hàng"""
        try:
            print("\n--- CẬP NHẬT KHÁCH HÀNG ---")
            
            ma = self.input_str("Mã KH cần cập nhật: ")
            
            kh = self.customerservice.lay(ma)
            if not kh:
                print(f"❌ Không tìm thấy KH có mã '{ma}'!")
                return
            
            print(f"\nThông tin hiện tại:")
            print(f"  Tên: {kh.ten}")
            print(f"  Liên hệ: {kh.lien_he}")
            print("\n(Nhấn Enter để giữ nguyên)")
            
            fields = {}
            
            ten_moi = input(f"Tên mới [{kh.ten}]: ").strip()
            if ten_moi:
                fields['ten'] = ten_moi
            
            lien_he_moi = input(f"Liên hệ mới [{kh.lien_he}]: ").strip()
            if lien_he_moi:
                fields['lien_he'] = lien_he_moi
            
            if fields:
                self.customerservice.capnhat(ma, **fields)
                print(f"✅ Đã cập nhật KH '{ma}' thành công!")
            else:
                print("⚠️  Không có thay đổi.")
                
        except Exception as e:
            print(f"❌ Lỗi khi cập nhật: {e}")
    
    def xoakhachhang(self):
        """Xóa khách hàng"""
        try:
            print("\n--- XÓA KHÁCH HÀNG ---")
            
            ma = self.input_str("Mã KH cần xóa: ")
            
            kh = self.customerservice.lay(ma)
            if not kh:
                print(f"❌ Không tìm thấy KH có mã '{ma}'!")
                return
            
            print(f"\n⚠️  Bạn có chắc muốn xóa KH '{kh.ten}'?")
            confirm = input("Nhập 'y' để xác nhận: ").strip().lower()
            
            if confirm == 'y':
                self.customerservice.xoa(ma)
                print(f"✅ Đã xóa KH '{ma}'!")
            else:
                print("❌ Đã hủy.")
                
        except Exception as e:
            print(f"❌ Lỗi khi xóa: {e}")
    
    def danhsachkhachhang(self):
        """Danh sách khách hàng"""
        try:
            print("\n--- DANH SÁCH KHÁCH HÀNG ---")
            
            ds = self.customerservice.laytatca()
            
            if not ds:
                print("⚠️  Chưa có khách hàng nào.")
                return
            
            rows = [[kh.ma, kh.ten, kh.lien_he] for kh in ds]
            headers = ["Mã KH", "Tên", "Liên hệ"]
            print(tabulate(rows, headers=headers, tablefmt="grid"))
            print(f"\n📊 Tổng số: {len(ds)} khách hàng")
            
        except Exception as e:
            print(f"❌ Lỗi: {e}")
    
    # ==================== IMPORT/EXPORT CSV ====================
    
    def quanlycsv(self):
        """Menu import/export CSV"""
        while True:
            try:
                print("\n" + "-"*50)
                print("--- IMPORT/EXPORT CSV ---")
                print("-"*50)
                print("1. Export sản phẩm ra CSV")
                print("2. Import sản phẩm từ CSV")
                print("3. Export nhà cung cấp ra CSV")
                print("4. Import nhà cung cấp từ CSV")
                print("5. Export khách hàng ra CSV")
                print("6. Import khách hàng từ CSV")
                print("0. Quay lại")
                print("-"*50)
                
                choice = input("Chọn: ").strip()
                
                if choice == '1':
                    self.export_sanpham_csv()
                elif choice == '2':
                    self.import_sanpham_csv()
                elif choice == '3':
                    self.export_nhacungcap_csv()
                elif choice == '4':
                    self.import_nhacungcap_csv()
                elif choice == '5':
                    self.export_khachhang_csv()
                elif choice == '6':
                    self.import_khachhang_csv()
                elif choice == '0':
                    break
                else:
                    print("❌ Lựa chọn không hợp lệ!")
                    
            except Exception as e:
                print(f"❌ Lỗi: {e}")
                continue
    
    def export_sanpham_csv(self):
        """Export danh sách sản phẩm ra file CSV"""
        try:
            ten_file = input("Tên file CSV [sanpham.csv]: ").strip() or "sanpham.csv"
            
            ds = self.productservice.laytatca()
            
            if not ds:
                print("⚠️  Không có dữ liệu để export!")
                return
            
            with open(ten_file, 'w', newline='', encoding='utf-8-sig') as f:
                writer = csv.writer(f)
                # Header
                writer.writerow(['Ma', 'Ten', 'DanhMuc', 'DonVi'])
                # Data
                for p in ds:
                    writer.writerow([p.ma, p.ten, p.danh_muc, p.don_vi])
            
            print(f"✅ Đã export {len(ds)} sản phẩm vào '{ten_file}'!")
            
        except Exception as e:
            print(f"❌ Lỗi khi export: {e}")
    
    def import_sanpham_csv(self):
        """Import sản phẩm từ file CSV"""
        try:
            ten_file = input("Tên file CSV [sanpham.csv]: ").strip() or "sanpham.csv"
            
            if not os.path.exists(ten_file):
                print(f"❌ File '{ten_file}' không tồn tại!")
                return
            
            count = 0
            with open(ten_file, 'r', encoding='utf-8-sig') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    try:
                        ma = row['Ma'].strip()
                        ten = row['Ten'].strip()
                        danh_muc = row['DanhMuc'].strip()
                        don_vi = row['DonVi'].strip()
                        
                        # Kiểm tra trùng
                        if not self.productservice.lay(ma):
                            self.productservice.them(ma, ten, danh_muc, don_vi)
                            count += 1
                        else:
                            print(f"⚠️  Bỏ qua mã '{ma}' (đã tồn tại)")
                    except Exception as e:
                        print(f"❌ Lỗi dòng: {row} - {e}")
                        continue
            
            print(f"✅ Đã import thành công {count} sản phẩm!")
            
        except Exception as e:
            print(f"❌ Lỗi khi import: {e}")
    
    def export_nhacungcap_csv(self):
        """Export nhà cung cấp ra CSV"""
        try:
            ten_file = input("Tên file CSV [nhacungcap.csv]: ").strip() or "nhacungcap.csv"
            
            ds = self.supplierservice.laytatca()
            
            if not ds:
                print("⚠️  Không có dữ liệu!")
                return
            
            with open(ten_file, 'w', newline='', encoding='utf-8-sig') as f:
                writer = csv.writer(f)
                writer.writerow(['Ma', 'Ten', 'LienHe'])
                for ncc in ds:
                    writer.writerow([ncc.ma, ncc.ten, ncc.lien_he])
            
            print(f"✅ Đã export {len(ds)} NCC vào '{ten_file}'!")
            
        except Exception as e:
            print(f"❌ Lỗi: {e}")
    
    def import_nhacungcap_csv(self):
        """Import nhà cung cấp từ CSV"""
        try:
            ten_file = input("Tên file CSV [nhacungcap.csv]: ").strip() or "nhacungcap.csv"
            
            if not os.path.exists(ten_file):
                print(f"❌ File '{ten_file}' không tồn tại!")
                return
            
            count = 0
            with open(ten_file, 'r', encoding='utf-8-sig') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    try:
                        ma = row['Ma'].strip()
                        ten = row['Ten'].strip()
                        lien_he = row['LienHe'].strip()
                        
                        if not self.supplierservice.lay(ma):
                            self.supplierservice.them(ma, ten, lien_he)
                            count += 1
                        else:
                            print(f"⚠️  Bỏ qua '{ma}' (đã tồn tại)")
                    except Exception as e:
                        print(f"❌ Lỗi dòng: {e}")
                        continue
            
            print(f"✅ Import {count} NCC thành công!")
            
        except Exception as e:
            print(f"❌ Lỗi: {e}")
    
    def export_khachhang_csv(self):
        """Export khách hàng ra CSV"""
        try:
            ten_file = input("Tên file CSV [khachhang.csv]: ").strip() or "khachhang.csv"
            
            ds = self.customerservice.laytatca()
            
            if not ds:
                print("⚠️  Không có dữ liệu!")
                return
            
            with open(ten_file, 'w', newline='', encoding='utf-8-sig') as f:
                writer = csv.writer(f)
                writer.writerow(['Ma', 'Ten', 'LienHe'])
                for kh in ds:
                    writer.writerow([kh.ma, kh.ten, kh.lien_he])
            
            print(f"✅ Đã export {len(ds)} khách hàng vào '{ten_file}'!")
            
        except Exception as e:
            print(f"❌ Lỗi: {e}")
    
    def import_khachhang_csv(self):
        """Import khách hàng từ CSV"""
        try:
            ten_file = input("Tên file CSV [khachhang.csv]: ").strip() or "khachhang.csv"
            
            if not os.path.exists(ten_file):
                print(f"❌ File '{ten_file}' không tồn tại!")
                return
            
            count = 0
            with open(ten_file, 'r', encoding='utf-8-sig') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    try:
                        ma = row['Ma'].strip()
                        ten = row['Ten'].strip()
                        lien_he = row['LienHe'].strip()
                        
                        if not self.customerservice.lay(ma):
                            self.customerservice.them(ma, ten, lien_he)
                            count += 1
                        else:
                            print(f"⚠️  Bỏ qua '{ma}' (đã tồn tại)")
                    except Exception as e:
                        print(f"❌ Lỗi dòng: {e}")
                        continue
            
            print(f"✅ Import {count} khách hàng thành công!")
            
        except Exception as e:
            print(f"❌ Lỗi: {e}")
    
    # ==================== HELPER FUNCTIONS ====================
    
    def input_str(self, msg: str) -> str:
        """Input chuỗi không rỗng"""
        while True:
            s = input(msg).strip()
            if s:
                return s
            print("❌ Không được để trống!")
    
    def input_float(self, msg: str) -> float:
        """Input số thực hợp lệ"""
        while True:
            try:
                return float(input(msg).strip())
            except ValueError:
                print("❌ Không hợp lệ!")
