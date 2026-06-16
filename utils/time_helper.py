from datetime import datetime, timedelta

def calculate_eta(flights):
    print("\n----- TÍNH TOÁN THỜI GIAN HẠ CÁNH (ETA) -----")
    flight_id = input("Nhập mã chuyến bay cần tính: ").strip().upper()
    
    target_flight = next((f for f in flights if f['flight_id'].upper() == flight_id), None)
    
    if target_flight:
        print(f"-> Chuyến bay {flight_id} cất cánh lúc: {target_flight['depart_time']}")
        try:
            depart_dt = datetime.strptime(target_flight['depart_time'], "%Y-%m-%d %H:%M:%S")
            eta_dt = depart_dt + timedelta(minutes=target_flight['duration_min'])
            print(f"-> Thời gian hạ cánh dự kiến (ETA): {eta_dt.strftime('%Y-%m-%d %H:%M:%S')}")
        except ValueError:
            print("Lỗi: Dữ liệu thời gian của chuyến bay không hợp lệ.")
    else:
        print(f"Không tìm thấy chuyến bay có mã {flight_id} trong hệ thống.")