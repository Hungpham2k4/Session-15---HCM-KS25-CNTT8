# Hệ Thống Quản Lý Kho Hàng & Doanh Thu (TechStore Inventory)
inventory_stock = 100
total_revenue = 0.0

menu = """
========== TECHSTORE MANAGEMENT SYSTEM ==========
1. Nhập thêm hàng vào kho
2. Bán hàng (Tính toán hóa đơn)
3. Xem báo cáo tổng quan
4. Thoát chương trình
=================================================
"""

def add_stock(amount):
    global inventory_stock
    inventory_stock += amount
    print(f"Đã nhập thành công {amount} sản phẩm.")
    print(f"Tồn kho hiện tại: {inventory_stock}")

def process_sale(quantity):
    global inventory_stock
    if quantity > inventory_stock:
        print(f"Lỗi: Không đủ hàng trong kho. Tồn kho hiện tại chỉ còn {inventory_stock}.")
        return False
    return True

def calculate_final_price(quantity, price):
    global inventory_stock, total_revenue
    discount = 0
    # - Tính tổng tiền tạm tính = quantity * price.
    total_temp = quantity * price
    # - Nếu tổng tiền ≥ 1000, giảm giá 10% (Tạo biến cục bộ(local) discount trong hàm).
    if total_temp >= 1000:
        discount = total_temp * 0.1 #10% => tổng / 100 * 10
    # - Cộng thêm 8% thuế VAT vào tổng tiền sau giảm giá.
    # => Tính thêm VAT
    vat = (total_temp - discount) * 0.08
    # - return giá trị tổng tiền cuối cùng (final_total).
    final_total = total_temp - discount + vat

    # - Trừ đi số lượng bán trong inventory_stock.
    inventory_stock -= quantity
    # - Cộng final_total vào tổng doanh thu toàn cục (total_revenue).
    total_revenue += final_total
    # - In hóa đơn thành công ra màn hình cho khách hàng.
    bill = f"""
-> Hóa đơn chi tiết:
Số lượng: {quantity} | Đơn giá: ${price}
Tạm tính: ${total_temp}
Giảm giá (10%): ${discount}
Thuế VAT (8%): ${vat}
Tổng thanh toán: ${final_total}
Đã bán thành công!
"""
    print(bill)

def print_report():
    global inventory_stock, total_revenue
    print(f"""
Tồn kho hiện tại: {inventory_stock} sản phẩm
Tổng doanh thu: ${total_revenue}
""")
    
def check_number(string):
    while True:
        number = int(input(f"Nhập {string}: "))
        if number > 0:
            return number
        print(f"{string} phải lớn hơn 0!")

try:
    while True:
        print(menu)
        select = int(input("Chọn chức năng (1-4): "))
        if select == 1:
            print("--- NHẬP HÀNG ---")
            amount = int(input("Nhập số lượng sản phẩm muốn thêm: "))
            add_stock(amount)
        elif select == 2:
            print("--- BÁN HÀNG ---")
            quantity = check_number("Số lượng mua")
            price = check_number("Đơn giá")
            if process_sale(quantity):
                calculate_final_price(quantity, price)
        elif select == 3:
            print("--- BÁO CÁO KINH DOANH ---")
            print_report()
        elif select == 4:
            print("Thoát chương trình thành công!")
            break
        else:
            print("Vui lòng chọn đúng chức năng từ (1 - 4)!")
except ValueError:
    print("Yêu cầu nhập số! Chọn chức năng (1-4): ")