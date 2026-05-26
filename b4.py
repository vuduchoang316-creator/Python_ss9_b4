# ) Phân tích và thiết kế giải pháp (Bắt buộc)
# Phân tích Input/Output: Xác định rõ dữ liệu đầu vào (kiểu dữ liệu), dữ liệu đầu ra mong đợi.
# Đề xuất giải pháp: Cách sử dụng các hàm, phương thức hợp lệ, kiểm tra dữ liệu hợp lệ và các bước thực hiện chương trình.
# Thiết kế thuật toán: Viết Pseudocode hoặc mô tả luồng chương trình.

# input choice và chose , new_order , update_order_by_position , delete_order_by_position , status 
# output in ra thống lê đơn hàng , danh sách đơn hàng hiện tại , thông báo thể hiện báo cáo xem thông tin đúng hay sai .

# cách xử lý : xử dụng while true , match case để lm menu , dùng list cơ bản để thụcuw hiện và methof string để chuẩn hóa dữ liệu .\

# Luồng thực thi : 
# ban đầu cho người dùng nhập vào các lựa chọn : 
# 1 . in ra màn hình các đơn hàng và trạng thái kèm theo 
# 2. hiện thêm menu thứ 2 , cho gừi dùng muốn update hoặc thêm mới hoặc xóa 
# 2.1 trong menu con khi người dùng vào đơn mới : sau đó chuẩn hóa rồi append lại cào list
# 2.2 nhập vào vị trí cần update sau đó chuẩn hóa dữ liệu rồi update lại vào list
# 2.3 nhập vào vị trí của đơn hàng cần xóa , lập điều kiện ràng buộc xem có vị trí đó hay không , nếu không có thì thông báo sai cho nhập lại , nếu có xóa đơn đéo khỏi list
# 3. Thống kê trạng thái đơn hành : tạo 4 biến đếm , duyệt vòng lặp và lập điều kiện nếu vào trạng thai nào thì sẽ cho count của thại thái đó tăng lên , cuối cùng in ra danh sách .
# 4. thoát 
order_list = [
    "GE001 - PENDING",
    "GE002 - DELIVERING",
    "GE003 - CANCELLED"
]
status_list = [ 
"PENDING",
"DELIVERING",
"COMPLETED",
"CANCELLED"]

while True: 
    print('''
===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====
1. Hiển thị danh sách đơn hàng
2. Cập nhật danh sách đơn hàng
3. Thống kê đơn hàng theo trạng thái
4. Thoát chương trình
''')
    choice = input("Nhập lựa chọn (1 -> 4): ")
    if not choice.isdigit():
        print("Lựa chọn không hợp lệ . Vui lòng chọn lại")
        continue
    else:
        choice = int(choice)
    match choice:
        case 1:
            for i,order in enumerate(order_list):
                print(f"{i + 1}. {order}")
        case 2:
            while True:
                print('''
----- CẬP NHẬT DANH SÁCH ĐƠN HÀNG -----
1. Thêm đơn hàng mới
2. Sửa đơn hàng theo vị trí
3. Xóa đơn hàng theo vị trí
4. Quay lại menu chính
''')
                chose = input("Nhập vào lựa chọn của bạn:")
                if not chose.isdigit():
                    print("Lựa chọn không hợp lệ. Vui lòng nhập lại")
                    continue
                else:
                    chose = int(chose)
                match chose:
                    case 1:
                        new_order = input("Nhập mã đơn hàng: ")
                        new_order = new_order.strip().upper() 
                        while True:
                            new_status = input("Nhập trạng thái đơn hàng: ")
                            new_status = new_status.strip().upper()
                            if new_status not in status_list:
                                print("Trạng thái đơn hàng không hợp lệ.")
                            else:
                                break
                        card_id_status = f"{new_order} - {new_status}"
                        order_list.append(card_id_status)
                        print("Thêm đơn hàng mới thành công")
                    case 2:
                        while True:
                            index_order = input("Nhập vị trí đơn hàng cần sửa: ")
                            if not index_order.isdigit():
                                print("Vị trí không hợp lệ, vui lòng nhập lại. ")
                                continue
                            else:
                                index_order = int(index_order)
                                break
                        real_index = index_order - 1
                        if real_index >= 0 and real_index < len(order_list):
                                print(order_list[real_index])
                                order_list[real_index] = input("Nhập thông tin thay đổi đơn hàng. ")
                                new_update_order = order_list[real_index].split("-")
                                for i in range(0,len(new_update_order)):
                                    new_update_order[i] = new_update_order[i].strip().upper()
                                order_list[real_index] = " - ".join(new_update_order)
                                print("Cập nhật thành công")
                                print(order_list[real_index])
                        else:
                            print("Không tồn tại đơn hàng nào có vị trí này.")
                    case 3:
                        
                        while True:
                            index_delete_order = input("Nhập vào vị trí đơn hàng cần xóa: ")
                            if not index_delete_order.isdigit():
                                print("Vị trí không hợp lệ , vui lòng chọn lại.")
                                continue
                            else:
                                index_delete_order = int(index_delete_order)
                                break
                        real_index  = index_delete_order - 1
                        if real_index >= 0 and real_index <= len(order_list):
                            order_list.pop(real_index)
                            print(f"Xóa đơn hàng {order_list[real_index]} thành công")
                        else:
                            print("Không tồn tại đơn hàng nào có vị trí này")
                    case 4:
                        print("Quay lại menu chính.")
                        break
                    case _:
                        print("Lựa chọn không hợp lệ vui lòng nhập lại.")
        case 3:
            count_pendding = 0
            count_delivering = 0
            count_completed = 0
            count_cancelled = 0 
            list_status = []
            for order in order_list:
                list_status.append(order.split("-")[1].strip())
            for order in list_status:
                if "PENDING" in order:
                    count_pendding += 1
                elif "DELIVERING" in order:
                    count_delivering += 1
                elif "COMPLETED" in order:
                    count_completed += 1
                elif "CANCELLED" in order:
                    count_cancelled += 1
            print(f'''
=== THỐNG KÊ ĐONE HÀNG ===
PENDING: {count_pendding}
DELIVERING: {count_delivering}
COMPLETED: {count_completed}
CANCELLED: {count_cancelled}

Tổng số đơn hàng : {len(order_list)}
{list_status}
''')        
        case 4:
            print("Thoát chương trình.")
            break
        case _:
            print("Lựa chọn không hợp lệ vui lòng chọn lại.")
        
