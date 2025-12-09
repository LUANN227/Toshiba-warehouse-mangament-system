# main.py - File chính chạy hệ thống quản lý kho
"""
File main để chạy đủ 3 chức năng CLI:
1. Quản lý Danh mục (CatalogManagerCLI)
2. Nghiệp vụ Kho (CLIQuanLyNghiepVu)
3. Thống kê & Báo cáo (ReportManagerCLI)
"""

import sys
import io

# Fix encoding cho Windows console để hiển thị tiếng Việt
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')

# Import services

# Import CLI
from cli import CLIQuanLyDanhMuc,CLIBaoCao, CLIQuanLyNghiepVu

# Import repositories và services cho nghiệp vụ kho
from kho_du_lieu import KhoSanPham,KhoNhaCungCap,KhoKhachHang,KhoTonKho,KhoPhieuNhap, KhoPhieuXuat
from dich_vu import DichVuKhachHang,DichVuSanPham,DichVuNhaCungCap,DichVuPhieu, DichVuBaoCao


def main():
    """Menu chính của hệ thống quản lý kho"""
    print("=" * 60)
    print("    HỆ THỐNG QUẢN LÝ KHO HÀNG")
    print("=" * 60)
    
    # =====================================================
    # 1. Khởi tạo repositories (kho dữ liệu)
    # =====================================================
    print("\n🔄 Đang khởi tạo repositories...")
    
    try:
        kho_san_pham = KhoSanPham()
        print("  ✅ KhoSanPham đã sẵn sàng")
    except Exception as e:
        print(f"  ❌ Lỗi KhoSanPham: {e}")
        kho_san_pham = None
    
    try:
        kho_nha_cung_cap = KhoNhaCungCap()
        print("  ✅ KhoNhaCungCap đã sẵn sàng")
    except Exception as e:
        print(f"  ❌ Lỗi KhoNhaCungCap: {e}")
        kho_nha_cung_cap = None
    
    try:
        kho_khach_hang = KhoKhachHang()
        print("  ✅ KhoKhachHang đã sẵn sàng")
    except Exception as e:
        print(f"  ❌ Lỗi KhoKhachHang: {e}")
        kho_khach_hang = None
    
    try:
        kho_ton_kho = KhoTonKho(kho_san_pham)
        print("  ✅ KhoTonKho đã sẵn sàng")
    except Exception as e:
        print(f"  ❌ Lỗi KhoTonKho: {e}")
        kho_ton_kho = None
    
    try:
        kho_phieu_nhap = KhoPhieuNhap(kho_nha_cung_cap, kho_san_pham)
        print("  ✅ KhoPhieuNhap đã sẵn sàng")
    except Exception as e:
        print(f"  ❌ Lỗi KhoPhieuNhap: {e}")
        kho_phieu_nhap = None
    
    try:
        kho_phieu_xuat = KhoPhieuXuat(kho_khach_hang, kho_san_pham)
        print("  ✅ KhoPhieuXuat đã sẵn sàng")
    except Exception as e:
        print(f"  ❌ Lỗi KhoPhieuXuat: {e}")
        kho_phieu_xuat = None
    
    # =====================================================
    # 2. Khởi tạo services
    # =====================================================
    print("\n🔄 Đang khởi tạo services...")
    
    try:
        product_service = DichVuSanPham(kho_san_pham)
        print("  ✅ ProductService đã sẵn sàng")
    except Exception as e:
        print(f"  ❌ Lỗi ProductService: {e}")
        product_service = None
    
    try:
        supplier_service = DichVuNhaCungCap(kho_nha_cung_cap)
        print("  ✅ SupplierService đã sẵn sàng")
    except Exception as e:
        print(f"  ❌ Lỗi SupplierService: {e}")
        supplier_service = None
    
    try:
        customer_service = DichVuKhachHang(kho_khach_hang)
        print("  ✅ CustomerService đã sẵn sàng")
    except Exception as e:
        print(f"  ❌ Lỗi CustomerService: {e}")
        customer_service = None
    
    # Khởi tạo DichVuPhieu cho nghiệp vụ kho
    dich_vu_phieu = None
    if all([kho_san_pham, kho_nha_cung_cap, kho_khach_hang, kho_ton_kho, kho_phieu_nhap, kho_phieu_xuat]):
        try:
            dich_vu_phieu = DichVuPhieu(
                kho_san_pham, kho_nha_cung_cap, kho_khach_hang,
                kho_ton_kho, kho_phieu_nhap, kho_phieu_xuat
            )
            print("  ✅ DichVuPhieu đã sẵn sàng")
        except Exception as e:
            print(f"  ❌ Lỗi DichVuPhieu: {e}")
    
    # Kiểm tra tối thiểu
    if not all([product_service, supplier_service, customer_service]):
        print("\n❌ Không thể khởi tạo đầy đủ các services!")
        print("   Vui lòng kiểm tra các file Excel cần thiết.")
        return
    
    print("\n✅ Tất cả services đã sẵn sàng!")
    
    # =====================================================
    # 3. Khởi tạo CLI
    # =====================================================
    cli_danh_muc = CLIQuanLyDanhMuc(
        productservice=product_service,
        supplierservice=supplier_service,
        customerservice=customer_service
    )
    
    cli_nghiep_vu = None
    if dich_vu_phieu:
        cli_nghiep_vu = CLIQuanLyNghiepVu(
            receipt_service=dich_vu_phieu,
            product_service=product_service
        )
    
    # Khởi tạo CLI Báo cáo
    cli_bao_cao = None
    if all([kho_ton_kho, kho_phieu_nhap, kho_phieu_xuat, kho_san_pham]):
        try:
            dich_vu_bao_cao = DichVuBaoCao(
                kho_ton_kho, kho_phieu_nhap, kho_phieu_xuat, kho_san_pham
            )
            # inventory_service và receipt_service có thể truyền None hoặc service thực
            cli_bao_cao = CLIBaoCao(
                report_service=dich_vu_bao_cao,
                inventory_service=kho_ton_kho,
                receipt_service=dich_vu_phieu
            )
            print("  ✅ DichVuBaoCao đã sẵn sàng")
        except Exception as e:
            print(f"  ❌ Lỗi DichVuBaoCao: {e}")
    
    # =====================================================
    # 4. Menu chính
    # =====================================================
    while True:
        try:
            print("\n" + "=" * 60)
            print("       MENU CHÍNH - HỆ THỐNG QUẢN LÝ KHO")
            print("=" * 60)
            print("1. 📦 Quản lý Danh mục (Sản phẩm, NCC, Khách hàng)")
            print("2. 📋 Nghiệp vụ Kho (Nhập/Xuất)")
            print("3. 📊 Thống kê & Báo cáo")
            print("0. 🚪 Thoát")
            print("=" * 60)
            
            choice = input("Chọn chức năng (0-3): ").strip()
            
            if choice == '1':
                # Quản lý Danh mục
                cli_danh_muc.run()
                
            elif choice == '2':
                # Nghiệp vụ Kho
                if cli_nghiep_vu:
                    cli_nghiep_vu.run()
                else:
                    print("\n⚠️  Chức năng Nghiệp vụ Kho chưa sẵn sàng.")
                    print("   Vui lòng kiểm tra các repositories cần thiết.")
                    input("Nhấn Enter để quay lại...")
                
            elif choice == '3':
                # Thống kê & Báo cáo
                if cli_bao_cao:
                    cli_bao_cao.run()
                else:
                    print("\n⚠️  Chức năng Báo cáo chưa sẵn sàng.")
                    print("   Vui lòng kiểm tra các repositories cần thiết.")
                    input("Nhấn Enter để quay lại...")
                
            elif choice == '0':
                print("\n" + "=" * 60)
                print("👋 Cảm ơn bạn đã sử dụng hệ thống!")
                print("=" * 60)
                break
                
            else:
                print("❌ Lựa chọn không hợp lệ! Vui lòng chọn 0-3.")
                
        except KeyboardInterrupt:
            print("\n\n👋 Thoát chương trình...")
            break
        except Exception as e:
            print(f"❌ Lỗi: {e}")
            continue


if __name__ == "__main__":
    main()
