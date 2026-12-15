"""Phần 2 (AI-1): chương trình menu VoltGo. Chạy: python main.py"""
from tram_sac import TramSac, chuan_hoa_bien_so
from lich_sac import LichSac
from tien_sac import tien_sac, dinh_dang_tien
from do_hieu_nang import do_goi_het

MENU = """===== VOLTGO - QUẢN LÝ TRẠM SẠC =====
1. Xe đến trạm
2. Gọi xe vào trụ sạc
3. Xe rời hàng chờ
4. Xem hàng chờ
5. Đặt lịch sạc
6. Huỷ lịch sạc
7. Hoàn tác lịch
8. Làm lại lịch
9. Tính tiền sạc
10. Đo hiệu năng hàng đợi
0. Thoát"""


def noi(ds):
    """Nối list biển số thành chuỗi, rỗng thì "trống"."""
    return ", ".join(ds) if ds else "trống"


def main():
    """Vòng lặp menu và xử lý thao tác người dùng."""
    tram = TramSac()
    lich = LichSac()
    print(MENU)
    while True:
        try:
            lua_chon = input("Chọn chức năng (0-10): ").strip()
        except (EOFError, KeyboardInterrupt):
            print("Tạm biệt!")
            break

        try:
            if lua_chon == "0":
                print("Tạm biệt!")
                break
            elif lua_chon == "1":
                bien_so = input("Biển số: ")
                pin = input("Phần trăm pin: ")
                loai, bs = tram.xe_den(bien_so, pin)
                ten_hang = "ưu tiên" if loai == "uu_tien" else "thường"
                print(f"Đã xếp {bs} vào hàng {ten_hang}.")
            elif lua_chon == "2":
                bs = tram.goi_xe()
                print(f"Mời xe {bs} vào trụ sạc." if bs else "Không có xe đang chờ.")
            elif lua_chon == "3":
                bs = chuan_hoa_bien_so(input("Biển số: "))
                if tram.roi_hang(bs):
                    print(f"Xe {bs} đã rời hàng chờ.")
                else:
                    print("Lỗi: Không tìm thấy xe trong hàng chờ")
            elif lua_chon == "4":
                uu_tien, thuong = tram.so_xe_cho()
                print(f"Ưu tiên ({uu_tien}): {noi(tram.hang_uu_tien.to_list())}")
                print(f"Thường ({thuong}): {noi(tram.hang_thuong.to_list())}")
                print(f"Vừa gọi: {noi(list(tram.gan_day))}")
            elif lua_chon == "5":
                bs = chuan_hoa_bien_so(input("Biển số: "))
                lich.dat_lich(bs)
                print(f"Đã đặt lịch cho {bs}.")
                print(f"Lịch sạc: {noi(lich.ds_lich)}")
            elif lua_chon == "6":
                bs = chuan_hoa_bien_so(input("Biển số: "))
                if not lich.huy_lich(bs):
                    print("Lỗi: Không có lịch của xe này")
                else:
                    print(f"Đã huỷ lịch của {bs}.")
                print(f"Lịch sạc: {noi(lich.ds_lich)}")
            elif lua_chon == "7":
                bs = lich.hoan_tac()
                print(f"Đã hoàn tác thao tác của {bs}." if bs else "Không có thao tác để hoàn tác.")
                print(f"Lịch sạc: {noi(lich.ds_lich)}")
            elif lua_chon == "8":
                bs = lich.lam_lai()
                print(f"Đã làm lại thao tác của {bs}." if bs else "Không có thao tác để làm lại.")
                print(f"Lịch sạc: {noi(lich.ds_lich)}")
            elif lua_chon == "9":
                raw = input("Số kWh: ").strip()
                try:
                    kwh = int(raw)
                    if not raw.isdigit() or not 1 <= kwh <= 200:
                        raise ValueError
                    print(f"Tiền sạc {kwh} kWh: {dinh_dang_tien(tien_sac(kwh))}")
                except ValueError:
                    print("Lỗi: Số kWh phải là số nguyên từ 1 đến 200")
            elif lua_chon == "10":
                print("n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)")
                for n, ms_list, ms_linked, ms_deque in do_goi_het((20000, 40000, 80000)):
                    print(f"{n} | {ms_list:.1f} | {ms_linked:.1f} | {ms_deque:.1f}")
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10.")
        except ValueError as loi:
            print(f"Lỗi: {loi}")
        except (EOFError, KeyboardInterrupt):
            print("Tạm biệt!")
            break
        print()


if __name__ == "__main__":
    main()
