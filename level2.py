saving_accounts = [
    {
        "account_id": "STK001",
        "customer_name": "Nguyễn Văn An",
        "balance": 50000000,
        "term_months": 6,
        "interest_rate": 6.5,
        "status": "active"
    },
    {
        "account_id": "STK002",
        "customer_name": "Trần Thị Bình",
        "balance": 120000000,
        "term_months": 12,
        "interest_rate": 7.2,
        "status": "active"
    }
]

while True:
    print("\n" + "=" * 50)
    print("===== HE THONG QUAN LY TAI KHOAN TIET KIEM TECHBANK =====")
    print("1. Xem danh sach so tiet kiem")
    print("2. Mo so tiet kiem moi")
    print("3. Cap nhat thong tin so tiet kiem")
    print("4. Tat toan so tiet kiem")
    print("5. Tinh lai du kien khi den han")
    print("6. Kiem tra dieu kien rut truoc han")
    print("7. Thoat chuong trinh")
    print("=" * 50)

    choice = input("Moi ban chon chuc nang (1-7): ").strip()

    match choice:
        case "1":
            if not saving_accounts:
                print("\nDanh sach so tiet kiem hien dang trong\n")
            else:
                print("\n===== DANH SACH SO TIET KIEM =====")
                for idx, acc in enumerate(saving_accounts, 1):
                    balance_str = f"{acc['balance']:,.0f}".replace(",", ",")
                    print(f"{idx}. Ma so: {acc['account_id']} | Khach hang: {acc['customer_name']} | "
                          f"So tien gui: {balance_str} | Ky han: {acc['term_months']} thang | "
                          f"Lai suat: {acc['interest_rate']}%/nam | Trang thai: {acc['status']}")
                print()

        case "2":
            print("\nMO SO TIET KIEM MOI")
            ma_so = input("Nhap ma so tiet kiem: ").strip().upper()
            if not ma_so:
                print("Ma so khong duoc de trong.\n")
                continue

            trung = False
            for acc in saving_accounts:
                if acc["account_id"] == ma_so:
                    trung = True
                    break
            if trung:
                print("Ma so tiet kiem da ton tai!\n")
                continue

            ten = input("Nhap ten khach hang: ").strip()
            if not ten:
                print("Ten khach hang khong duoc de trong\n")
                continue

            try:
                so_tien = int(input("Nhap so tien gui: "))
                if so_tien <= 0:
                    print("So tien gui hoac ky han khong hop le\n")
                    continue
            except ValueError:
                print("So tien gui hoac ky han khong hop le\n")
                continue

            try:
                ky_han = int(input("Nhap ky han gui theo thang: "))
                if ky_han <= 0:
                    print("So tien gui hoac ky han khong hop le\n")
                    continue
            except ValueError:
                print("So tien gui hoac ky han khong hop le\n")
                continue

            try:
                lai_suat = float(input("Nhap lai suat nam (%): "))
                if lai_suat <= 0:
                    print("Lai suat khong hop le!\n")
                    continue
            except ValueError:
                print("Lai suat khong hop le!\n")
                continue

            saving_accounts.append({
                "account_id": ma_so,
                "customer_name": ten,
                "balance": so_tien,
                "term_months": ky_han,
                "interest_rate": lai_suat,
                "status": "active"
            })
            print(f"Da mo so tiet kiem {ma_so} cho khach hang {ten}\n")

        case "3":
            print("\nCAP NHAT SO TIET KIEM")
            ma_capnhat = input("Nhap ma so tiet kiem can cap nhat: ").strip().upper()

            tim_thay = None
            for acc in saving_accounts:
                if acc["account_id"] == ma_capnhat:
                    tim_thay = acc
                    break

            if tim_thay is None:
                print("Khong tim thay ma so tiet kiem!\n")
                continue

            if tim_thay["status"] != "active":
                print("Khong the cap nhat so tiet kiem da tat toan!\n")
                continue

            ten_moi = input("Nhap ten khach hang moi: ").strip()
            if not ten_moi:
                print("Ten khach hang khong duoc de trong\n")
                continue

            try:
                tien_moi = int(input("Nhap so tien gui moi: "))
                if tien_moi <= 0:
                    print("So tien gui hoac ky han khong hop le\n")
                    continue
            except ValueError:
                print("So tien gui hoac ky han khong hop le\n")
                continue

            try:
                kyhan_moi = int(input("Nhap ky han moi theo thang: "))
                if kyhan_moi <= 0:
                    print("So tien gui hoac ky han khong hop le\n")
                    continue
            except ValueError:
                print("So tien gui hoac ky han khong hop le\n")
                continue

            try:
                laisuat_moi = float(input("Nhap lai suat nam moi (%): "))
                if laisuat_moi <= 0:
                    print("Lai suat khong hop le!\n")
                    continue
            except ValueError:
                print("Lai suat khong hop le!\n")
                continue

            tim_thay["customer_name"] = ten_moi
            tim_thay["balance"] = tien_moi
            tim_thay["term_months"] = kyhan_moi
            tim_thay["interest_rate"] = laisuat_moi
            print(f"Da cap nhat so {ma_capnhat} thanh cong\n")

        case "4":
            print("\nTAT TOAN SO TIET KIEM")
            ma_tattoan = input("Nhap ma so tiet kiem can tat toan: ").strip().upper()

            tim_thay = None
            for acc in saving_accounts:
                if acc["account_id"] == ma_tattoan:
                    tim_thay = acc
                    break

            if tim_thay is None:
                print("Khong tim thay ma so tiet kiem!\n")
                continue

            if tim_thay["status"] == "closed":
                print("So nay da duoc tat toan truoc do.\n")
            else:
                tim_thay["status"] = "closed"
                print(f"Da tat toan so {ma_tattoan}. Trang thai: closed\n")

        case "5":
            print("\nTINH LAI DU KIEN KHI DEN HAN")
            ma_tinh = input("Nhap ma so tiet kiem can tinh lai: ").strip().upper()

            tim_thay = None
            for acc in saving_accounts:
                if acc["account_id"] == ma_tinh:
                    tim_thay = acc
                    break

            if tim_thay is None:
                print("Khong tim thay ma so tiet kiem\n")
                continue

            if tim_thay["status"] != "active":
                print("Khong the thao tac voi so tiet kiem da tat toan\n")
                continue

            so_tien_goc = tim_thay["balance"]
            lai_suat_nam = tim_thay["interest_rate"]
            ky_han_thang = tim_thay["term_months"]

            tien_lai = so_tien_goc * (lai_suat_nam / 100) * (ky_han_thang / 12)
            tong_nhan = so_tien_goc + tien_lai

            goc_str = f"{so_tien_goc:,.0f}".replace(",", ",")
            lai_str = f"{tien_lai:,.0f}".replace(",", ",")
            tong_str = f"{tong_nhan:,.0f}".replace(",", ",")

            print(f"\nSo {ma_tinh} - {tim_thay['customer_name']}")
            print(f"   So tien gui: {goc_str}")
            print(f"   Lai suat: {lai_suat_nam}%/nam, Ky han: {ky_han_thang} thang")
            print(f"   Tien lai du kien: {lai_str}")
            print(f"   Tong tien nhan khi den han: {tong_str}\n")

        case "6":
            print("\nKIEM TRA RUT TRUOC HAN")
            ma_kiemtra = input("Nhap ma so tiet kiem can kiem tra: ").strip().upper()

            tim_thay = None
            for acc in saving_accounts:
                if acc["account_id"] == ma_kiemtra:
                    tim_thay = acc
                    break

            if tim_thay is None:
                print("Khong tim thay ma so tiet kiem\n")
                continue

            if tim_thay["status"] != "active":
                print("Khong the thao tac voi so tiet kiem da tat toan\n")
                continue

            try:
                thang_gui = int(input("Nhap so thang thuc gui: "))
                if thang_gui <= 0:
                    print("So thang thuc gui khong hop le!\n")
                    continue
            except ValueError:
                print("So thang thuc gui khong hop le!\n")
                continue

            goc = tim_thay["balance"]
            ky_han_goc = tim_thay["term_months"]

            if thang_gui < ky_han_goc:
                lai_suat_ap_dung = 0.5
                print(f"Rut truoc han (da gui {thang_gui} thang, ky han {ky_han_goc} thang)")
                print(f"   Ap dung lai suat khong ky han: {lai_suat_ap_dung}%/nam")
            else:
                lai_suat_ap_dung = tim_thay["interest_rate"]
                print(f"Du dieu kien huong lai dung han ({thang_gui} thang >= {ky_han_goc} thang)")
                print(f"   Ap dung lai suat: {lai_suat_ap_dung}%/nam")

            tien_lai_thuc = goc * (lai_suat_ap_dung / 100) * (thang_gui / 12)
            tong_thuc_nhan = goc + tien_lai_thuc

            goc_str = f"{goc:,.0f}".replace(",", ",")
            lai_str = f"{tien_lai_thuc:,.0f}".replace(",", ",")
            tong_str = f"{tong_thuc_nhan:,.0f}".replace(",", ",")

            print(f"\nSo {ma_kiemtra} - {tim_thay['customer_name']}")
            print(f"   So tien gui: {goc_str}")
            print(f"   So thang thuc gui: {thang_gui}")
            print(f"   Tien lai thuc nhan: {lai_str}")
            print(f"   Tong tien thuc nhan: {tong_str}\n")

        case "7":
            print("\nCam on ban da su dung he thong! Tam biet.\n")
            break

        case _:
            print("Lua chon khong hop le, vui long nhap lai (1-7)\n")