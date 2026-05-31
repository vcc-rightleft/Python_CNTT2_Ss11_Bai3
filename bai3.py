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

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Thêm sản phẩm mới")
    print("3. Cập nhật thông tin sản phẩm")
    print("4. Xóa sản phẩm theo mã")
    print("5. Thoát chương trình")
    
    choice = input("Mời bạn nhập lựa chọn (1-5): ").strip()
    if choice == '1':
        if not product_list:
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            print("Danh sách sản phẩm hiện tại:")
            for index, p in enumerate(product_list, 1):
                print(f"{index}. Mã SP: {p['product_id']} | Tên: {p['product_name']} | Giá: {p['price']} | Số lượng: {p['quantity']}")
              
    elif choice == '2':
        new_id = input("- Nhập mã sản phẩm: ").strip().upper()
        is_duplicate = any(p["product_id"] == new_id for p in product_list)
        if is_duplicate:
            print("Lỗi: Mã sản phẩm bị trùng!")
            continue
            
        new_name = input("- Nhập tên sản phẩm: ").strip()
        
        new_price_str = input("- Nhập giá sản phẩm: ").strip()
        if not new_price_str.isdigit() or int(new_price_str) <= 0:
            print("Lỗi: Giá không hợp lệ!")
            continue
            
        new_qty_str = input("- Nhập số lượng sản phẩm: ").strip()
        if not new_qty_str.isdigit() or int(new_qty_str) <= 0:
            print("Lỗi: Số lượng không hợp lệ!")
            continue
            
        product_list.append({
            "product_id": new_id,
            "product_name": new_name,
            "price": int(new_price_str),
            "quantity": int(new_qty_str)
        })
        print("Thêm sản phẩm thành công!")
        
    elif choice == '3':
        update_id = input("Nhập mã sản phẩm cần cập nhật: ").strip().upper()
        found_product = None
        
        for p in product_list:
            if p["product_id"] == update_id:
                found_product = p
                break
                
        if not found_product:
            print("Không tìm thấy mã sản phẩm cần cập nhật!")
        else:
            new_name = input(f"- Nhập tên sản phẩm mới (Cũ: {found_product['product_name']}): ").strip()
            
            new_price_str = input(f"- Nhập giá sản phẩm mới (Cũ: {found_product['price']}): ").strip()
            if not new_price_str.isdigit() or int(new_price_str) <= 0:
                print("Lỗi: Giá không hợp lệ! Hủy cập nhật.")
                continue
                
            new_qty_str = input(f"- Nhập số lượng mới (Cũ: {found_product['quantity']}): ").strip()
            if not new_qty_str.isdigit() or int(new_qty_str) <= 0:
                print("Lỗi: Số lượng không hợp lệ! Hủy cập nhật.")
                continue
                
            found_product["product_name"] = new_name
            found_product["price"] = int(new_price_str)
            found_product["quantity"] = int(new_qty_str)
            print("Cập nhật thông tin sản phẩm thành công!")

    elif choice == '4':
        delete_id = input("Nhập mã sản phẩm cần xóa: ").strip().upper()
        found_index = -1
        
        for i, p in enumerate(product_list):
            if p["product_id"] == delete_id:
                found_index = i
                break
                
        if found_index == -1:
            print("Không tìm thấy mã sản phẩm cần xoá!")
        else:
            del product_list[found_index]
            print(f"Đã xóa thành công sản phẩm mã {delete_id}!")
    elif choice == '5':
        print("Thoát chương trình. Hẹn gặp lại!")
        break
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")