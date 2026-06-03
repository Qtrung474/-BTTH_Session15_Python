# Biến toàn cục (Global Variables): inventory_stock và total_revenue được khởi tạo ở cấp độ cao nhất của tệp 
# (bên ngoài tất cả các hàm). Chúng đóng vai trò lưu trữ trạng thái lâu dài của hệ thống. Bất kỳ hàm nào cần thay đổi giá trị của hai 
# biến này (như add_stock và process_sale) đều phải sử dụng từ khóa global để báo cho Python biết không được tạo ra biến cục bộ mới trùng tên.
# Biến cục bộ (Local Variables): Các biến như amount, quantity, price (nhận từ tham số đầu vào) và subtotal, discount, vat, 
# final_total (tạo ra trong quá trình tính toán) là các biến cục bộ.
# Chúng chỉ tồn tại trong bộ nhớ khi hàm đang thực thi và sẽ bị hủy ngay khi hàm kết thúc (return).
# Việc tách bạch này giúp hàm tính toán (calculate_final_price) trở thành một hàm "sạch",
# dễ dàng tái sử dụng mà không lo can thiệp nhầm vào dữ liệu chung của hệ thống.

inventory_stock = 100
total_revenue = 0.0

def add_stock(amount):
    global inventory_stock
    inventory_stock = inventory_stock + amount
    print("Đã nhập thành công", amount, "sản phẩm.")
    print("Tồn kho hiện tại:", inventory_stock)

def calculate_final_price(quantity, price):
    subtotal = quantity * price
    discount = 0.0
    
    if subtotal >= 1000:
        discount = subtotal * 0.10
        
    after_discount = subtotal - discount
    vat = after_discount * 0.08
    final_total = after_discount + vat
    
    print("-> Hóa đơn chi tiết:")
    print("Số lượng:", quantity, "| Đơn giá: $", price)
    print("Tạm tính: $", subtotal)
    print("Giảm giá (10%): $", discount)
    print("Thuế VAT (8%): $", vat)
    print("Tổng thanh toán: $", final_total)
    
    return final_total

def process_sale(quantity, price):
    global inventory_stock
    global total_revenue
    
    if quantity > inventory_stock:
        print("Lỗi: Không đủ hàng. Tồn kho hiện tại chỉ còn", inventory_stock)
        return
        
    final_total = calculate_final_price(quantity, price)
    
    inventory_stock = inventory_stock - quantity
    total_revenue = total_revenue + final_total
    print("Đã bán thành công!")

def print_report():
    print("--- BÁO CÁO KINH DOANH ---")
    print("Tồn kho hiện tại:", inventory_stock, "sản phẩm")
    print("Tổng doanh thu: $", total_revenue)

while True:
    print("\n========== TECHSTORE MANAGEMENT SYSTEM ==========")
    print("1. Nhập thêm hàng vào kho")
    print("2. Bán hàng")
    print("3. Xem báo cáo tổng quan")
    print("4. Thoát chương trình")
    
    choice = input("Chọn chức năng (1-4): ")
    
    if choice == '1':
        print("--- NHẬP HÀNG ---")
        amount_str = input("Nhập số lượng sản phẩm muốn thêm: ")
        
        if amount_str.isdigit():
            amount = int(amount_str)
            if amount > 0:
                add_stock(amount)
            else:
                print("Dữ liệu nhập vào phải lớn hơn 0.")
        else:
            print("Lỗi: Vui lòng nhập số nguyên.")
            
    elif choice == '2':
        print("--- BÁN HÀNG ---")
        quantity_str = input("Nhập số lượng mua: ")
        price_str = input("Nhập đơn giá ($): ")
        
        try:
            quantity = int(quantity_str)
            price = float(price_str)
            
            if quantity > 0 and price > 0:
                process_sale(quantity, price)
            else:
                print("Dữ liệu nhập vào phải lớn hơn 0.")
        except ValueError:
            print("Lỗi: Vui lòng nhập đúng kiểu dữ liệu số.")
            
    elif choice == '3':
        print_report()
        
    elif choice == '4':
        break
        
    else:
        print("Lựa chọn không hợp lệ.")