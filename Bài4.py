product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7
    }
]


while True:
    choice = input("""
    ===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====
    1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho
    2. Bán sản phẩm cho khách
    3. Nhập thêm hàng vào kho
    4. Xem báo cáo doanh thu
    5. Thoát chương trình
    Mời bạn nhập lựa chọn: """)

    if not choice.isdigit():
        print("Vui lòng nhập số!")
        continue

    choice = int(choice)

    match choice:
        case 1:
            if len(product_list) == 0:
                print("Danh sách sản phẩm hiện đang trống!")
            else:
                print("\nDanh sách sản phẩm hiện tại:")
                for index, value in enumerate(product_list, start=1):
                    if value["quantity"] == 0:
                        status = "Hết hàng"
                    elif value["quantity"] <= 5:
                        status = "Sắp hết hàng"
                    else:
                        status = "Còn hàng"

                    print(f'{index}. Mã SP: {value["product_id"]} | Tên: {value["product_name"]} | Giá: {value["price"]} | Số lượng: {value["quantity"]} | Đã bán: {value["sold"]} | Trạng thái: {status}')
        case 2:
            product_id = input("Nhập Mã sản phẩm muốn mua: ").strip().upper()

            found = False
            for product in product_list:
                if product_id == product["product_id"]:
                    found = True
                    quantity = int(input("Nhập số lượng bạn muốn MUA: "))
                    while quantity <=0 :
                        quantity = int(input("Nhập số lượng không hợp lệ! Vui lòng nhập số lượng MUA (>0): "))

                    while quantity > product["quantity"]:
                        quantity = int(input(f"Số lượng trong kho không đủ ({product['quantity']}). Vui lòng nhập lại!"))
                        
                    product["quantity"] -= quantity
                    product["sold"] += quantity

                    print("----- HÓA ĐƠN THANH TOÁN -----")
                    print(f"Số lượng đã mua: {quantity}")
                    print(f"Số tiền Thanh Toán: {quantity * product['price']}")

                    break
            
            if found == False:
                print("Không tìm thấy sản phẩm cần Mua!")
        
        case 3:
            product_id = input("Nhập Mã sản phẩm muốn THÊM: ").strip().upper()

            found = False
            for product in product_list:
                if product_id == product["product_id"]:
                    found = True
                    quantity = int(input("Nhập số lượng bạn muốn THÊM: "))
                    while quantity <=0 :
                        quantity = int(input("Nhập số lượng không hợp lệ! Vui lòng nhập số lượng THÊM (>0): "))

                    product["quantity"] += quantity

                    print("Thêm Thành Công")
                    break
            
            if found == False:
                print("Không tìm thấy sản phẩm cần THÊM!")


        case 4:
            print("\n===== BÁO CÁO DOANH THU CỬA HÀNG YODY =====")
            
            total_price = 0
            best_product = product_list[0]

            for index, product in enumerate(product_list, start=1):
                final_price = product["price"] * product["sold"]
                total_price += final_price
                print(f"{index}. {product["product_name"]} | Đã bán: {product["sold"]} | Doanh thu: {final_price}")

                if product["sold"] > best_product["sold"]:
                    best_product = product

            print(f"Tổng doanh thu: {total_price:,} VND")
            print(f"Sản phẩm bán chạy nhất: {best_product["product_name"]}")
        case 5:
            print("Đang thoát chương trình...")
            break
        case _:
            print("Lựa chọn nhập không hợp lệ! Vui lòng nhập lại (1-5):")
        
