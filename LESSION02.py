data = [
    ("Levi", 120, 2500),      # Dữ liệu chuẩn
    ("SofM", 150),            # Lỗi API: Bị thiếu mất trường MMR (Tuple chỉ có 2 phần tử)
    ("Optimus", 100, "N/A")   # Lỗi dữ liệu: Điểm MMR bị ghi chữ "N/A"
]

# Hàm xử lý dồn cục, có cơ chế bẫy lỗi
def process(ds):
    print("--- BẢNG TÍNH THƯỞNG RP ---")
    for p in ds:
        t = p[0]
        m = p[1]
        
        # Kiểm tra số lượng phần tử trong tuple
        if len(p) < 3:
            print(f"Tuyển thủ {t} có dữ liệu không hợp lệ: Thiếu trường MMR.")
            continue
        
        r = p[2]  # Lấy điểm MMR
        
        # Xử lý lỗi dữ liệu và ép kiểu
        try:
            r = float(r)  # Chuyển đổi MMR sang số thực
            # Tính toán tiền thưởng
            b = (m * 10) + (r * 0.5)
            print(f"Tuyển thủ {t} nhận được {b:.2f} RP")
        except ValueError:
            print(f"Tuyển thủ {t} có dữ liệu không hợp lệ: Điểm MMR không phải là số.")

# Chạy hệ thống
process(data)
'''
Lỗi IndexError: tuple index out of range xảy ra khi bạn cố gắng truy cập một chỉ số không tồn tại trong tuple.
Khi dữ liệu của "SofM" được sửa thành ("SofM", 150, 2800), chương trình sẽ chạy bình thường cho "Levi" và "SofM". Tuy nhiên, khi đến "Optimus", dòng code r = p[2] sẽ lấy giá trị "N/A". Khi chương trình cố gắng thực hiện int(r) trong phép tính tiền thưởng, nó sẽ ném ra lỗi ValueError vì "N/A" không thể chuyển đổi thành số nguyên.
Việc chèn lệnh print("Đang xử lý:", p) sẽ in ra thông tin của từng tuyển thủ trước khi thực hiện phép toán. Điều này giúp bạn dễ dàng theo dõi dữ liệu mà chương trình đang xử lý. Nếu có lỗi xảy ra, bạn sẽ biết chính xác dữ liệu nào đã gây ra lỗi, từ đó dễ dàng xác định nguyên nhân và sửa chữa.
players_data,player_info,player_name,matches_played,mmr,reward_points
'''