# (1) Phân tích lỗi theo yêu cầu
# Câu 1: Biến total_points khai báo ở dòng 2 là biến toàn cục (Global),
# vì nó được định nghĩa bên ngoài mọi hàm và có thể truy cập từ nhiều nơi.
#
# Câu 2: Thông báo lỗi UnboundLocalError: local variable 'total_points' referenced before assignment
# xuất hiện vì khi trong hàm có phép gán total_points = total_points + points_earned,
# Python tự coi total_points là biến cục bộ mới, nhưng chưa được gán giá trị ban đầu.
# Do đó, tham chiếu đến nó gây lỗi.
#
# Câu 3: Nếu chỉ đọc (print) biến total_points bên trong hàm mà không gán,
# chương trình sẽ không lỗi, vì Python cho phép đọc biến toàn cục.
#
# Câu 4: Cách sửa 1: dùng từ khóa global để báo cho Python biết rằng
# total_points bên trong hàm chính là biến toàn cục bên ngoài.
# Ví dụ: global total_points
#
# Câu 5: Cách sửa 2 (clean code hơn): viết hàm dạng pure function,
# nhận tổng điểm cũ và điểm mới làm tham số, sau đó return tổng điểm mới.
# Như vậy không phụ thuộc vào biến toàn cục, code rõ ràng và ít lỗi ngầm hơn.

# (2) Sửa code theo Cách 2 (ưu tiên)

# Hàm cộng điểm thưởng (pure function)
def add_reward_points(current_points, points_earned):
    new_total = current_points + points_earned
    print("Đã cộng thêm", points_earned, "điểm.")
    return new_total  # trả về tổng điểm mới

# Tổng điểm ban đầu của khách hàng
total_points = 100

# Khách mua hàng được thưởng 50 điểm
total_points = add_reward_points(total_points, 50)

# In ra kết quả
print("Tổng điểm hiện tại của khách hàng:", total_points)
