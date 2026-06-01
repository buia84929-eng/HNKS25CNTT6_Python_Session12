cart_items = [
    {
        "id": "P001",
        "name": "Dien thoai iphone 15",
        "number": 1,
        "price": 25000000
    },
    {
        "id": "P002",
        "name": "Op lung Silicon",
        "number": 2,
        "price": 150000
    }
]

while True:
    print('''
============================================
        SHOPEE CART MANAGEMENT SYSTEM
============================================
1. Xem chi tiết giỏ hàng & Tính tổng tiền
2. Thêm Sản phẩm mới / Cộng dồn số lượng
3. Cập nhật số lượng của một sản phẩm
4. Xóa sản phẩm khỏi giỏ hàng
5. Thoát chương trình
============================================
''')
    choice = input('Mời bạn chọn chức năng (1-5): ').strip()

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        continue
    choice = int(choice)
    if choice not in range(1, 6):
        print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        continue

    match choice:
        case 1:
            print('-------- CHI TIẾT GIỎ HÀNG --------')
            print(f"{'STT':<5} | {'Mã SP':<10} | {'Tên Sản Phẩm':<30} | {'SL':<5} | {'Đơn Giá':<15} | {'Thành Tiền':<15}")
            print('-' * 100)
            total_quantity = 0
            total_price = 0
            for index, item in enumerate(cart_items, start=1):
                item_total = item["number"] * item["price"]
                total_quantity += item["number"]
                total_price += item_total
                print(f"{index:<5} | {item['id']:<10} | {item['name']:<30} | {item['number']:<5} | {item['price']:>15,}đ | {item_total:>15,}đ")
            print('-' * 100)
            print(f"Tổng số lượng sản phẩm trong giỏ: {total_quantity}")
            print(f"TỔNG TIỀN THANH TOÁN: {total_price:,}đ")
        
        case 2:
            new_id = input("- Nhập mã sản phẩm: ").strip().upper()
            new_name = input("- Nhập tên sản phẩm: ").strip()
            new_number = int(input("- Nhập số lượng: ").strip())
            new_price = float(input("- Nhập đơn giá: ").strip())

            if new_number <= 0 or new_price < 0:
                print("Lỗi! Số lượng phải > 0 và đơn giá không được âm.")
                continue

            for item in cart_items:
                if item["id"] == new_id:
                    item["number"] += new_number
                    print("Sản phẩm đã tồn tại, đã cộng dồn số lượng mới vào số lượng cũ.")
                    break
            else:
                new_item = {
                    "id": new_id,
                    "name": new_name,
                    "number": new_number,
                    "price": new_price
                }
                cart_items.append(new_item)
                print("Đã thêm sản phẩm mới vào giỏ hàng.")

        case 3:
            update_id = input("- Nhập mã sản phẩm cần cập nhật số lượng: ").strip().upper()
            for item in cart_items:
                if item["id"] == update_id:
                    new_number = int(input("- Nhập số lượng mới: ").strip())
                    if new_number <= 0:
                        print("Lỗi! Số lượng phải > 0.")
                        continue
                    item["number"] = new_number
                    print("Đã cập nhật số lượng sản phẩm.")
                    break
            else:
                print("Mã sản phẩm không tồn tại trong giỏ hàng.")

        case 4:
            delete_id = input("- Nhập mã sản phẩm cần xóa: ").strip().upper()
            for index, item in enumerate(cart_items):
                if item["id"] == delete_id:
                    del cart_items[index]
                    print("Đã xóa sản phẩm khỏi giỏ hàng.")
                    break
            else:
                print("Mã sản phẩm không tồn tại trong giỏ hàng.")

        case 5:
            print("Thoát chương trình.")
            break

        case _:
            print("Lựa chọn không hợp lệ, vui lòng chọn lại.")

# input/ output : đầu vào nhập từ 1-5 để chọn, đầu ra hiển thị giỏ hàng và tổng tiền, thông báo khi thêm, cập nhật, xóa sản phẩm thành công hoặc lỗi.
# giải pháp : sử dụng vòng lặp while để tạo menu chức năng, sử dụng match case để xử lý các lựa chọn của người dùng, sử dụng list để lưu trữ thông tin
# thuật toán :
# 1. Hiển thị menu chức năng
# 2. Nhận lựa chọn của người dùng
# 3. Xử lý lựa chọn bằng match case
# 4. Thực hiện các thao tác tương ứng với từng lựa chọn (xem giỏ hàng, thêm sản phẩm, cập nhật số lượng, xóa sản phẩm, thoát chương trình)
