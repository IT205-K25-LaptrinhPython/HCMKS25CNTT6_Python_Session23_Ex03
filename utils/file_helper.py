import os

def create_log_folder():
    print("\n----- KHỞI TẠO THƯ MỤC HỆ THỐNG -----")
    current_file_path = os.path.abspath(__file__)
    utils_dir = os.path.dirname(current_file_path)
    project_root = os.path.dirname(utils_dir)
    folder_path = os.path.join(project_root, "aviation_logs")
    
    if not os.path.exists(folder_path):
        print(f"[SYSTEM] Thư mục 'aviation_logs' chưa tồn tại. Đang tiến hành khởi tạo tại:\n{folder_path}")
        os.mkdir(folder_path)
        print("[SYSTEM] Tạo thư mục thành công!")
    else:
        print("[SYSTEM] Thư mục đã tồn tại, bỏ qua bước khởi tạo.")