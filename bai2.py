import functools

product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5"
]

def display_product_labels():
    print("--- DANH SÁCH TEM NHÃN ---")
    template = "Mã: {ma:<10} | Tên: {ten:<20} | Giá: {gia} VND | Rating: {rating}*"
    
    for item in product_list:
        try:
            parts = item.split("-")
            if len(parts) != 4:
                raise IndexError
                
            ma, ten, gia_str, rating_str = parts
            
            if not gia_str.isdigit():
                print(f"Bỏ qua sản phẩm [{ma}] do sai định dạng giá tiền.")
                continue
                
            gia_formatted = f"{int(gia_str):,}"
            
            data_dict = {
                "ma": ma,
                "ten": ten,
                "gia": gia_formatted,
                "rating": rating_str
            }
            print(template.format_map(data_dict))
            
        except IndexError:
            print("Bỏ qua sản phẩm do sai cấu trúc dữ liệu.")

def sort_products_smartly():
    print("\n--- SẮP XẾP SẢN PHẨM ---")
    
    def get_sort_key(item):
        try:
            parts = item.split("-")
            if len(parts) != 4:
                return (-1.0, 0)
                
            price_str = parts[2]
            if not price_str.isdigit():
                return (-1.0, 0)
                
            rating = float(parts[3])
            price = int(price_str)
            return (-rating, price)
        except (IndexError, ValueError):
            return (-1.0, 0)

    global product_list
    product_list.sort(key=get_sort_key)
    print("Đã sắp xếp thành công! Cập nhật danh sách:")
    
    for index, item in enumerate(product_list, 1):
        print(f"{index}. {item}")

def calculate_total_inventory_value():
    print("--- TỔNG GIÁ TRỊ KHO ---")
    prices = []
    
    for item in product_list:
        try:
            parts = item.split("-")
            if len(parts) != 4:
                continue
            price_str = parts[2]
            if price_str.isdigit():
                prices.append(int(price_str))
        except IndexError:
            continue

    if not prices:
        print("Không có dữ liệu giá hợp lệ để tính tổng.")
        return 0

    total_value = functools.reduce(lambda acc, curr: acc + curr, prices)
    print(f"Tổng giá trị các mặt hàng hiện tại là: {total_value:,} VND.")
    return total_value

def start_ecommerce_analytics():
    while True:
        print("============= E-COMMERCE ANALYTICS =============")
        print("1. Hiển thị tem nhãn sản phẩm (format_map & F-String)")
        print("2. Sắp xếp sản phẩm thông minh (sort key)")
        print("3. Tính tổng giá trị kho hàng (reduce)")
        print("4. Đóng hệ thống")
        print("================================================")
        
        choice = input("Chọn chức năng (1-4): ").strip()
        
        if choice == "1":
            display_product_labels()
        elif choice == "2":
            sort_products_smartly()
        elif choice == "3":
            calculate_total_inventory_value()
        elif choice == "4":
            print("Đang đóng hệ thống. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng nhập từ 1 đến 4.")

start_ecommerce_analytics()