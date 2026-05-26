# code đã triển khai
order_list = ["GE001", "GE002", "GE003"]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Thêm đơn hàng mới")
    print("3. Xóa đơn hàng theo mã")
    print("4. Thoát chương trình")

    lua_chon = input("Nhập lựa chọn của bạn: ")

    if not lua_chon.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    lua_chon = int(lua_chon)

    if lua_chon == 1:
        if len(order_list) == 0:
            print("Danh sách đơn hàng hiện đang trống.")
        else:
            print("Danh sách đơn hàng hiện tại:")

            for i in range(len(order_list)):
                print(f"{i + 1}. {order_list[i]}")

    elif lua_chon == 2:
        ma_don_hang = input("Nhập mã đơn hàng mới: ").strip().upper()

        order_list.append(ma_don_hang)

        print("Thêm đơn hàng thành công!")

    elif lua_chon == 3:
        ma_can_xoa = input("Nhập mã đơn hàng cần xóa: ").strip().upper()

        if ma_can_xoa in order_list:
            order_list.remove(ma_can_xoa)

            print("Xóa đơn hàng thành công!")
        else:
            print("Không tìm thấy mã đơn hàng cần xóa!")

    elif lua_chon == 4:
        print("Thoát chương trình.")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")