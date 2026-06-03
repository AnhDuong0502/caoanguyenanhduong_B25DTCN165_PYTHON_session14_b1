# Hàm tính tổng tiền đơn hàng
from session14.baimau import total


def calculate_final_price(price, discount, shipping_fee):
    total = price - (price * discount) + shipping_fee
    return total
# Ham đang ket thuc tại đây

# Đơn hàng mua áo thun: Giá 100000, giảm giá 10% (0.1), phí ship 15000
# Gọi ham đe tinh tiền
order_total = calculate_final_price(100000, 15000, 0.1)

# Hệ thống cong them 5000 phí đong goi vao tổng tiền đơn hàng
final_payment = order_total + 5000

print("Khach hang can thanh toan:", final_payment)