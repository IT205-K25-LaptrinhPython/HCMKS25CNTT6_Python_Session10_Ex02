# Phân tích Input / Output
# Đầu vào (Input): Lựa chọn menu (chuỗi số từ "1" đến "5"), Lựa chọn menu phụ.
# Thông tin nhập từ bàn phím: Tên bài hát (chuỗi), Số thứ tự / index (số nguyên).
# Đầu ra (Output): Giao diện menu dòng lệnh hiển thị lặp lại sau mỗi thao tác.
# Các thông báo trạng thái: "Đã thêm...", "Đã xóa...", "Danh sách phát hiện đang trống!", "Vị trí không hợp lệ."

# Đề xuất giải pháp & Cấu trúc dữ liệu
# Lưu trữ dữ liệu: Sử dụng cấu trúc List (mảng 1 chiều) cơ bản trong Python để lưu tên các bài hát. 
# Điều khiển chương trình: Dùng vòng lặp while True để giữ menu luôn chạy. 
# Sử dụng match...case để rẽ nhánh các chức năng chính giống hệt bài mẫu giỏ hàng.
# Sử dụng các hàm có sẵn của List: append() (thêm cuối), insert() (chèn), remove() (xóa theo tên), pop() (xóa theo vị trí), sort() (sắp xếp A-Z), len() (đếm số lượng).
# Bắt lỗi (Edge cases): Dùng phương thức isdigit() để kiểm tra người dùng có nhập đúng số nguyên không để chống crash app. 

# Thiết kế thuật toán (Luồng chi tiết)
# Chức năng 1 (Thêm bài hát): 
# - Hiển thị menu phụ. 
# - Nếu chọn 1: dùng append() đẩy bài hát vào cuối. 
# - Nếu chọn 2: kiểm tra index hợp lệ (từ 0 đến len(playlist)), rồi dùng insert() để chèn.
# Chức năng 2 (Xem danh sách): 
# - Kiểm tra len() == 0, nếu rỗng thì báo lỗi.
# - Nếu có dữ liệu, dùng vòng lặp for kết hợp enumerate(start=1) để in danh sách kèm số thứ tự.
# Chức năng 3 (Xóa bài hát):
# - Kiểm tra danh sách rỗng.
# - Nếu xóa theo tên: dùng 'in' để kiểm tra tồn tại, có thì remove(), không thì báo lỗi.
# - Nếu xóa theo index: kiểm tra index có nằm trong khoảng 0 đến len()-1 không, hợp lệ thì dùng pop().
# Chức năng 4 (Sắp xếp/Trích xuất):
# - Kiểm tra danh sách rỗng. 
# - Nếu sắp xếp: gọi list.sort().
# - Nếu lấy 3 bài đầu: dùng vòng lặp for duyệt 3 phần tử đầu tiên hoặc list[:3].
# Chức năng 5 (Thoát): In lời chào và dùng break để ngắt vòng lặp while.


playlist = []
while True:
    print("\n========== MENU QUẢN LÝ DANH SÁCH PHÁT ==========")
    print("1. Thêm bài hát vào danh sách phát")
    print("2. Xem danh sách phát")
    print("3. Xóa bài hát khỏi danh sách")
    print("4. Sắp xếp và trích xuất danh sách")
    print("5. Thoát chương trình")
    print("=================================================") 
    choice = input("Nhập lựa chọn của bạn: ")
    match choice:
        case "1":
            print("\n--- THÊM BÀI HÁT ---")
            print("1. Thêm vào cuối danh sách")
            print("2. Chèn vào vị trí cụ thể")
            sub_choice = input("Nhập lựa chọn: ")        
            match sub_choice:
                case "1":
                    song_name = input("Nhập tên bài hát: ")
                    playlist.append(song_name)
                    print(f"Thành công! Tổng số bài hát hiện tại trong playlist: {len(playlist)}")              
                case "2":
                    song_name = input("Nhập tên bài hát: ")
                    idx_input = input("Nhập số thứ tự (index) muốn chèn: ")
                    
                    if not idx_input.lstrip('-').isdigit():
                        print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")
                    else:
                        idx = int(idx_input)
                        if idx < 0 or idx > len(playlist):
                            print("Vị trí không hợp lệ.")
                        else:
                            playlist.insert(idx, song_name)
                            print(f"Thành công! Tổng số bài hát hiện tại trong playlist: {len(playlist)}")               
                case _:
                    print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")
        case "2":
            if len(playlist) == 0:
                print("Danh sách phát hiện đang trống!")
            else:
                print("\n--- DANH SÁCH PHÁT ---")
                for index, song in enumerate(playlist, start=1):
                    print(f"{index}. {song}")
                print(f"Tổng số bài hát: {len(playlist)}")
        case "3":
            if len(playlist) == 0:
                print("Danh sách phát hiện đang trống!")
            else:
                print("\n--- XÓA BÀI HÁT ---")
                print("1. Xóa theo tên bài hát")
                print("2. Xóa theo số thứ tự")
                sub_choice = input("Nhập lựa chọn: ")             
                match sub_choice:
                    case "1":
                        song_name = input("Nhập tên bài hát cần xóa: ")
                        if song_name in playlist:
                            playlist.remove(song_name)
                            print(f"Đã xóa bài hát [{song_name}] khỏi danh sách.")
                        else:
                            print("Không tìm thấy bài hát trong danh sách phát.")                   
                    case "2":
                        idx_input = input("Nhập số thứ tự (index) cần xóa: ")
                        
                        if not idx_input.lstrip('-').isdigit():
                            print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")
                        else:
                            idx = int(idx_input)
                            if idx < 0 or idx >= len(playlist):
                                print("Vị trí không hợp lệ.")
                            else:
                                removed_song = playlist.pop(idx)
                                print(f"Đã xóa bài hát [{removed_song}] khỏi danh sách.")                   
                    case _:
                        print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")
        case "4":
            if len(playlist) == 0:
                print("Danh sách phát hiện đang trống!")
            else:
                print("\n--- SẮP XẾP VÀ TRÍCH XUẤT DANH SÁCH ---")
                print("1. Sắp xếp danh sách phát theo bảng chữ cái A-Z")
                print("2. Hiển thị 3 bài hát đầu tiên")
                sub_choice = input("Nhập lựa chọn: ")              
                match sub_choice:
                    case "1":
                        playlist.sort()
                        print("Đã sắp xếp thành công! Hãy chọn tính năng Xem danh sách (2) để kiểm tra.")                   
                    case "2":
                        print("\n--- 3 BÀI HÁT ĐẦU TIÊN ---")
                        max_items = min(3, len(playlist))
                        for i in range(max_items):
                            print(f"{i+1}. {playlist[i]}")                    
                    case _:
                        print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")
        case "5":
            print("Cảm ơn bạn đã sử dụng dịch vụ. Tạm biệt!")
            break          
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")