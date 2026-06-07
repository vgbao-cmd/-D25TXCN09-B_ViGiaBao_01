players = []

while True:
    print("\n===== QUẢN LÝ CẦU THỦ BÓNG ĐÁ =====")
    print("1. Hiển thị danh sách cầu thủ")
    print("2. Thêm mới cầu thủ")
    print("3. Cập nhật thông tin cầu thủ")
    print("4. Xóa cầu thủ")
    print("5. Tìm kiếm cầu thủ")
    print("6. Sắp xếp danh sách cầu thủ")
    print("7. Thống kê cầu thủ theo danh hiệu")
    print("8. Thống kê số lượng cầu thủ theo danh hiệu")
    print("9. Hiển thị cầu thủ có nhiều và ít danh hiệu nhất")
    print("10. Thoát")

    choice = input("Chọn chức năng: ")

    match choice:
        case "1":
            if len(players) == 0:
                print("Danh sách rỗng!")
            else:
                for p in players:
                    print(p)

        case "2":
            ma_ct = input("Nhập mã cầu thủ: ")

            trung = False
            for p in players:
                if p["ma_ct"] == ma_ct:
                    trung = True
                    break

            if trung:
                print("Mã cầu thủ đã tồn tại!")
            else:
                ten_ct = input("Nhập tên cầu thủ: ")
                so_tran = int(input("Nhập số trận: "))
                ban_thang = int(input("Nhập số bàn thắng: "))
                kien_tao = int(input("Nhập số kiến tạo: "))

                diem_thanh_tich = ban_thang * 2 + kien_tao

                if diem_thanh_tich > 40:
                    danh_hieu = "Vàng"
                elif diem_thanh_tich >= 20:
                    danh_hieu = "Bạc"
                else:
                    danh_hieu = "Đồng"

                player = {
                    "ma_ct": ma_ct,
                    "ten_ct": ten_ct,
                    "so_tran": so_tran,
                    "ban_thang": ban_thang,
                    "kien_tao": kien_tao,
                    "diem_thanh_tich": diem_thanh_tich,
                    "danh_hieu": danh_hieu
                }

                players.append(player)
                print("Thêm cầu thủ thành công!")

        case "3":
            ma_ct = input("Nhập mã cầu thủ cần cập nhật: ")

            found = False
            for p in players:
                if p["ma_ct"] == ma_ct:
                    found = True

                    p["so_tran"] = int(input("Nhập số trận mới: "))
                    p["ban_thang"] = int(input("Nhập số bàn thắng mới: "))
                    p["kien_tao"] = int(input("Nhập số kiến tạo mới: "))

                    p["diem_thanh_tich"] = p["ban_thang"] * 2 + p["kien_tao"]

                    if p["diem_thanh_tich"] > 40:
                        p["danh_hieu"] = "Vàng"
                    elif p["diem_thanh_tich"] >= 20:
                        p["danh_hieu"] = "Bạc"
                    else:
                        p["danh_hieu"] = "Đồng"

                    print("Cập nhật thành công!")
                    break

            if not found:
                print("Không tìm thấy cầu thủ!")

        case "4":
            ma_ct = input("Nhập mã cầu thủ cần xóa: ")

            found = False
            for p in players:
                if p["ma_ct"] == ma_ct:
                    players.remove(p)
                    found = True
                    print("Xóa thành công!")
                    break

            if not found:
                print("Không tìm thấy cầu thủ!")

        case "5":
            ten = input("Nhập tên cầu thủ cần tìm: ").lower()

            found = False
            for p in players:
                if ten in p["ten_ct"].lower():
                    print(p)
                    found = True

            if not found:
                print("Không tìm thấy cầu thủ!")

        case "6":
            players.sort(key=lambda x: x["ban_thang"], reverse=True)
            print("Đã sắp xếp theo bàn thắng giảm dần!")

        case "7":
            danh_hieu = input("Nhập danh hiệu (Vàng/Bạc/Đồng): ")

            found = False
            for p in players:
                if p["danh_hieu"].lower() == danh_hieu.lower():
                    print(p)
                    found = True

            if not found:
                print("Không có cầu thủ nào!")

        case "8":
            vang = 0
            bac = 0
            dong = 0

            for p in players:
                if p["danh_hieu"] == "Vàng":
                    vang += 1
                elif p["danh_hieu"] == "Bạc":
                    bac += 1
                else:
                    dong += 1

            print("Vàng:", vang)
            print("Bạc:", bac)
            print("Đồng:", dong)

        case "9":
            if len(players) == 0:
                print("Danh sách rỗng!")
            else:
                max_player = players[0]
                min_player = players[0]

                for p in players:
                    if p["diem_thanh_tich"] > max_player["diem_thanh_tich"]:
                        max_player = p

                    if p["diem_thanh_tich"] < min_player["diem_thanh_tich"]:
                        min_player = p

                print("\nCầu thủ có nhiều danh hiệu nhất:")
                print(max_player)

                print("\nCầu thủ có ít danh hiệu nhất:")
                print(min_player)

        case "10":
            print("Thoát chương trình!")
            break

        case _:
            print("Lựa chọn không hợp lệ!")