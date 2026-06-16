from datetime import datetime

def check_duplicate_id(flight_id, flight_list):
    """Hàm Helper kiểm tra mã chuyến bay bị trùng (Bẫy 1)"""
    clean_id = flight_id.strip().upper()
    for flight in flight_list:
        if flight['flight_id'].upper() == clean_id:
            return True
    return False

def add_new_flight(flights):
    print("\n----- TIẾP NHẬN CHUYẾN BAY MỚI -----")
    flight_id = input("Nhập mã chuyến bay: ").strip().upper()
    
    if check_duplicate_id(flight_id, flights):
        print(f"Lỗi: Mã chuyến bay {flight_id} đã tồn tại trong hệ thống!")
        return

    try:
        passengers = int(input("Nhập số lượng hành khách: "))
        depart_time = input("Nhập thời gian cất cánh (YYYY-MM-DD HH:MM:SS): ").strip()
        
        try:
            datetime.strptime(depart_time, "%Y-%m-%d %H:%M:%S")
        except ValueError:
            print("Sai định dạng thời gian! Vui lòng nhập đúng chuẩn YYYY-MM-DD HH:MM:SS")
            return
            
        duration_min = int(input("Nhập số phút bay: "))
        
        flights.append({
            "flight_id": flight_id,
            "passengers": passengers,
            "depart_time": depart_time,
            "duration_min": duration_min
        })
        print(f">> Thêm chuyến bay {flight_id} thành công!")
        
    except ValueError:
        print("Lỗi: Số lượng hành khách và Số phút bay phải là số nguyên!")