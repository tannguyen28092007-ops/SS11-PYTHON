product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 15
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 10
    }
]
def normalize_product_id(product_id):
    return product_id.strip().upper()
def find_product_index(product_id):
    for index in range(len(product_list)):
        if product_list[index]["product_id"] == product_id:
            return index
    return -1
def is_positive_integer(value):
    if not value.isdigit():
        return False

    return int(value) > 0
def show_products():
    if len(product_list) == 0:
        print("Danh sách sản phẩm hiện đang trống.")
        return

    print("Danh sách sản phẩm hiện tại:")

    for index, product in enumerate(product_list, start=1):
        print(
            f"{index}. Mã SP: {product['product_id']} | "
            f"Tên: {product['product_name']} | "
            f"Giá: {product['price']} | "
            f"Số lượng: {product['quantity']}"
        )
def add_product():
    product_id = normalize_product_id(
        input("Nhập mã sản phẩm: ")
    )

    if find_product_index(product_id) != -1:
        print("Mã sản phẩm bị trùng")
        return

    product_name = input("Nhập tên sản phẩm: ").strip()

    price = input("Nhập giá sản phẩm: ")
    quantity = input("Nhập số lượng sản phẩm: ")

    if not is_positive_integer(price):
        print("Giá không hợp lệ")
        return

    if not is_positive_integer(quantity):
        print("Số lượng không hợp lệ")
        return

    product = {
        "product_id": product_id,
        "product_name": product_name,
        "price": int(price),
        "quantity": int(quantity)
    }

    product_list.append(product)

    print("Thêm sản phẩm thành công")

def update_product():
    product_id = normalize_product_id(
        input("Nhập mã sản phẩm cần cập nhật: ")
    )

    index = find_product_index(product_id)

    if index == -1:
        print("Không tìm thấy mã sản phẩm cần cập nhật!")
        return

    product_name = input("Nhập tên sản phẩm mới: ").strip()

    price = input("Nhập giá sản phẩm mới: ")
    quantity = input("Nhập số lượng mới: ")

    if not is_positive_integer(price):
        print("Giá không hợp lệ")
        return

    if not is_positive_integer(quantity):
        print("Số lượng không hợp lệ")
        return

    product_list[index]["product_name"] = product_name
    product_list[index]["price"] = int(price)
    product_list[index]["quantity"] = int(quantity)

    print("Cập nhật sản phẩm thành công")
def delete_product():
    product_id = normalize_product_id(
        input("Nhập mã sản phẩm cần xóa: ")
    )

    index = find_product_index(product_id)

    if index == -1:
        print("Không tìm thấy mã sản phẩm cần xoá!")
        return

    product_list.pop(index)

    print("Xóa sản phẩm thành công")

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Thêm sản phẩm mới")
    print("3. Cập nhật thông tin sản phẩm")
    print("4. Xóa sản phẩm theo mã")
    print("5. Thoát chương trình")

    choice = input("Chọn chức năng: ")

    if choice == "1":
        show_products()

    elif choice == "2":
        add_product()

    elif choice == "3":
        update_product()

    elif choice == "4":
        delete_product()

    elif choice == "5":
        print("Thoát chương trình")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")