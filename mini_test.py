parking_lot = []

while True:
    print("\n===== SMART PARKING SYSTEM =====")
    print("1. Check-in")
    print("2. Báo cáo tồn kho")
    print("3. Tìm kiếm xe")
    print("4. Check-out")
    print("5. Thoát")

    choice_input = input("Nhập lựa chọn: ").strip()
    
    if choice_input == "":
        print("[Lỗi]: Lựa chọn không được để trống!")
        continue

    if not choice_input.isdigit():
        print("[Lỗi]: Lựa chọn không hợp lệ. Vui lòng nhập từ 1-5!")
        continue
        
    choice = int(choice_input)

    match choice:

        case 1:
            while True:
                plate = input("Nhập biển số: ").strip()
    
                if plate == "":
                    print("[Lỗi]: Biển số xe không được để trống!")
                    continue
                break

            found = False
            for vehicle in parking_lot:
                if vehicle["plate"] == plate:
                    found = True
                    break
                
            if found:
                print("[Lỗi]: Xe với biển số này đã tồn tại trong bãi!")
                continue
            
            while True:
                vehicle_type_input = input("Nhập loại xe (1-Xe máy, 2-Ô tô): ").strip()
                

                if vehicle_type_input == "":
                    print("[Lỗi]: Loại xe không được để trống!")
                    continue

                if vehicle_type_input.isdigit():
                    vehicle_type = int(vehicle_type_input)
                    if vehicle_type in (1, 2):
                        break
                print("[Lỗi]: Loại xe không hợp lệ (1: Xe máy, 2: Ô tô)!")

            while True:
                entry_time_input = input("Nhập giờ vào: ").strip()
                
                if entry_time_input == "":
                    print("[Lỗi]: Giờ vào không được để trống!")
                    continue

                if entry_time_input.isdigit():
                    entry_time = int(entry_time_input)
                    break
                print("[Lỗi]: Giờ vào phải là số!")
                
            max_id = 0
            for v in parking_lot:
                if v["id"] > max_id:
                    max_id = v["id"]
            new_id = max_id + 1

            vehicle = {
                "id": new_id,      
                "plate": plate,
                "type": vehicle_type,
                "entry_time": entry_time
            }

            parking_lot.append(vehicle)
            print(f"[Thành công]: Xe {plate} đã được đăng ký vào bãi với ID: {new_id}.")


        case 2:
            if not parking_lot:
                print("[Thông báo]: Hiện tại bãi xe không có phương tiện nào.")
            else:
                print(f"\n{'ID':<5}{'Biển số':<15}{'Loại xe':<12}{'Giờ vào'}")
                print("-" * 40)

                for vehicle in parking_lot:
                    vehicle_name = "Xe máy" if vehicle["type"] == 1 else "Ô tô"

                    print(
                        f"{vehicle['id']:<5}"
                        f"{vehicle['plate']:<15}"
                        f"{vehicle_name:<12}"
                        f"{vehicle['entry_time']}"
                    )

        case 3:
            while True:
                plate = input("Nhập biển số cần tìm: ").strip()
                if plate == "":
                    print("[Lỗi]: Vui lòng nhập biển số để tìm kiếm!")
                    continue
                break

            for vehicle in parking_lot:
                if vehicle["plate"] == plate:
                    print("Thông tin chi tiết:", vehicle)
                    break
            else:
                print(f"[Lỗi]: Không tìm thấy biển số {plate} trong hệ thống!")

        case 4:
            while True:
                plate = input("Nhập biển số xe cần ra: ").strip()
                if plate == "":
                    print("[Lỗi]: Vui lòng nhập biển số để check-out!")
                    continue
                break

            target_vehicle = None
            for vehicle in parking_lot:
                if vehicle["plate"] == plate:
                    target_vehicle = vehicle
                    break
            if target_vehicle is None:
                print(f"[Lỗi]: Không tìm thấy biển số {plate} trong hệ thống!")
                continue

            while True:
                exit_time_input = input("Nhập giờ ra: ").strip()
               
                if exit_time_input == "":
                    print("[Lỗi]: Giờ ra không được để trống!")
                    continue

                if exit_time_input.isdigit():
                    exit_time = int(exit_time_input)

                    if exit_time < target_vehicle["entry_time"]:
                        print("[Lỗi]: Giờ ra phải sau hoặc bằng giờ vào!")
                        break 
                    else:

                        duration = exit_time - target_vehicle["entry_time"]
                        if target_vehicle["type"] == 1:
                            fee = duration * 5000
                        else:
                            fee = duration * 10000

                        print(f"Tổng phí phải trả: {fee} VNĐ")
                        saved_id = target_vehicle["id"]
                        parking_lot.remove(target_vehicle)
                        print(f"[Thành công]: Đã xóa xe ID {saved_id} thành công!")
                        break
                else:
                    print("[Lỗi]: Giờ ra phải là số!")

        case 5:
            print("Đã thoát chương trình!")
            break

        case _:
            print("[Lỗi]: Lựa chọn không hợp lệ. Vui lòng nhập từ 1-5!")
