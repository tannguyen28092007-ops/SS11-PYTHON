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
def normalize_product_id(product_id):
    return product_id.strip().upper()
def find_product_index(product_id):
    for index in range(len(product_list)):
        if product_list[index]["product_id"] == product_id:
            return index
    return -1


def is_positive_number(value):
    return value.isdigit() and int(value) > 0


def get_stock_status(quantity):
    if quantity == 0:
        return "Hết hàng"
    elif quantity <= 5:
        return "Sắp hết hàng"
    return "Còn hàng"
def show_products():
    if len(product_list) == 0:
        print("Danh sách sản phẩm hiện đang trống.")
        return

    print("Danh sách sản phẩm hiện tại:")

    for index, product in enumerate(product_list, start=1):
        status = get_stock_status(product["quantity"])

        print(
            f"{index}. "
            f"Mã SP: {product['product_id']} | "
            f"Tên: {product['product_name']} | "
            f"Giá: {product['price']} | "
            f"Tồn kho: {product['quantity']} | "
            f"Đã bán: {product['sold']} | "
            f"Trạng thái: {status}"
        )
def sell_product():
    product_id = normalize_product_id(
        input("Nhập mã sản phẩm khách muốn mua: ")
    )

    index = find_product_index(product_id)

    if index == -1:
        print("Không tìm thấy sản phẩm cần bán")
        return

    quantity = input("Nhập số lượng khách mua: ")

    if not is_positive_number(quantity):
        print("Số lượng mua không hợp lệ")
        return

    quantity = int(quantity)

    if quantity > product_list[index]["quantity"]:
        print("Số lượng trong kho không đủ để bán")
        return

    product_list[index]["quantity"] -= quantity
    product_list[index]["sold"] += quantity

    total_price = quantity * product_list[index]["price"]

    print("Bán hàng thành công")
    print("Khách cần thanh toán:", total_price)
def import_product():
    product_id = normalize_product_id(
        input("Nhập mã sản phẩm cần nhập thêm: ")
    )

    index = find_product_index(product_id)

    if index == -1:
        print("Không tìm thấy sản phẩm cần nhập kho")
        return

    quantity = input("Nhập số lượng nhập thêm: ")

    if not is_positive_number(quantity):
        print("Số lượng nhập kho không hợp lệ")
        return

    quantity = int(quantity)

    product_list[index]["quantity"] += quantity

    print("Nhập kho thành công")
def revenue_report():
    total_revenue = 0
    total_sold = 0

    best_seller_name = ""
    best_seller_quantity = -1

    print("===== BÁO CÁO DOANH THU CỬA HÀNG YODY =====")

    for index, product in enumerate(product_list, start=1):
        revenue = product["price"] * product["sold"]

        total_revenue += revenue
        total_sold += product["sold"]

        if product["sold"] > best_seller_quantity:
            best_seller_quantity = product["sold"]
            best_seller_name = product["product_name"]

        print(
            f"{index}. "
            f"{product['product_name']} | "
            f"Đã bán: {product['sold']} | "
            f"Doanh thu: {revenue}"
        )

    if total_sold == 0:
        print("Chưa có doanh thu phát sinh.")
        return

    print()
    print("Tổng doanh thu:", total_revenue)
    print("Sản phẩm bán chạy nhất:", best_seller_name)

while True:
    print("\n===== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY =====")
    print("1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho")
    print("2. Bán sản phẩm cho khách hàng")
    print("3. Nhập thêm hàng vào kho")
    print("4. Xem báo cáo doanh thu")
    print("5. Thoát chương trình")

    choice = input("Chọn chức năng: ")

    if choice == "1":
        show_products()

    elif choice == "2":
        sell_product()

    elif choice == "3":
        import_product()

    elif choice == "4":
        revenue_report()

    elif choice == "5":
        print("Thoát chương trình")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")