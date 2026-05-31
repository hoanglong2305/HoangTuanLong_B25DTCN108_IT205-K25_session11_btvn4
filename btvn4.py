# input: nhập case menu, id sản phẩm bán, id và số lượng sản phẩm muốn thêm,...
# output: danh sách sản phẩm, kết quả bán / thêm sản phẩm, báo cáo doanh thu, thông báo kết thúc chương trình

# giải pháp: sử dụng dict, validate các dữ liệu để tránh bẫy dữ liệu,...
# luồng chương trình: nhập case mene --> id và số lượng sản phẩm bán / thêm vào --> hiển thị báo cáo doanh thu

products = [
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
    print("\n====== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY ======")
    print("1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho")
    print("2. Bán sản phẩm cho khách hàng")
    print("3. Nhập thêm hàng vào kho")
    print("4. Xem báo cáo doanh thu")
    print("5. Thoát chương trình")
    
    user_choice = int(input("Nhập lựa chọn của bạn (1-5): "))
    
    match user_choice:
        case 1:
            if len(products) == 0:
                print("Danh sách sản phẩm hiện đang trống.")
            else:
                print("Danh sách sản phẩm hiện tại:")
                item_no = 1
                for product in products:
                    stock_status = ""
                    if product["quantity"] == 0:
                        stock_status = "Hết hàng"
                    elif product["quantity"] < 5:
                        stock_status = "Sắp hết hàng"
                    else:
                        stock_status = "Còn hàng"
                        
                    print(f"{item_no}. Mã SP: {product['product_id']} | Tên: {product['product_name']} | Giá: {product['price']} | Tồn kho: {product['quantity']} | Đã bán: {product['sold']} | Trạng thái: {stock_status}")
                    item_no += 1
                    
        case 2:
            input_id = input("Nhập mã sản phẩm khách muốn mua: ")
            product_id = input_id.strip().upper()
            
            target_product = None
            for product in products:
                if product["product_id"] == product_id:
                    target_product = product
                    break
                    
            if target_product is None:
                print("Không tìm thấy mã sản phẩm cần bán")
                continue
                
            sale_qty = int(input("Nhập số lượng khách mua: "))
            
            if sale_qty <= 0:
                print("Số lượng mua/Nhập kho không hợp lệ")
                continue
                
            if sale_qty > target_product["quantity"]:
                print("Số lượng trong kho không đủ để bán")
                continue
                
            target_product["quantity"] -= sale_qty
            target_product["sold"] += sale_qty
            receipt_amount = sale_qty * target_product["price"]
            print(f"Bán hàng thành công! Số tiền khách cần thanh toán: {receipt_amount}")
            
        case 3:
            input_id = input("Nhập mã sản phẩm cần nhập thêm: ")
            product_id = input_id.strip().upper()
            
            target_product = None
            for product in products:
                if product["product_id"] == product_id:
                    target_product = product
                    break
                    
            if target_product is None:
                print("Không tìm thấy mã sản phẩm cần bán/Nhập kho")
                continue
                
            restock_qty = int(input("Nhập số lượng nhập thêm: "))
            
            if restock_qty <= 0:
                print("Số lượng mua/Nhập kho không hợp lệ")
                continue
                
            target_product["quantity"] += restock_qty
            print("Nhập hàng vào kho thành công!")
            
        case 4:
            is_revenue_generated = False
            for product in products:
                if product["sold"] > 0:
                    is_revenue_generated = True
                    break
                    
            if not is_revenue_generated:
                print("Chưa có doanh thu phát sinh.")
            else:
                print("\n====== BÁO CÁO DOANH THU CỬA HÀNG YODY ======")
                item_no = 1
                grand_total_revenue = 0
                highest_sales_volume = -1
                top_product_name = ""
                
                for product in products:
                    item_revenue = product["price"] * product["sold"]
                    grand_total_revenue += item_revenue
                    
                    print(f"{item_no}. {product['product_name']} | Đã bán: {product['sold']} | Doanh thu: {item_revenue}")
                    item_no += 1
                    
                    if product["sold"] > highest_sales_volume:
                        highest_sales_volume = product["sold"]
                        top_product_name = product["product_name"]
                        
                print(f"\nTổng doanh thu: {grand_total_revenue}")
                print(f"Sản phẩm bán chạy nhất: {top_product_name}")
                
        case 5:
            print("Thoát chương trình. Sau đó dừng chương trình.")
            break
            
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")