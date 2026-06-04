blood_inventory = [
    "BL001-Nguyen Van A-O+-250-31/12/2026",
    "BL002-Tran Thi B-A--350-15/11/2026",
    "BL003-Le Van C-AB+-250-20/10/2026"
]


def find_blood_bag(inventory, bag_id):

    bag_id = bag_id.strip().upper()

    for index in range(len(inventory)):
        parts = inventory[index].split("-")
        if parts[0] == bag_id:
            return index

    return -1


def display_inventory(inventory):
 
    print("\n--- DANH SÁCH KHO MÁU ---")

    if len(inventory) == 0:
        print("Kho máu hiện chưa có túi máu nào.")
        return

    print("Mã Túi | Người Hiến       | Nhóm Máu | Thể Tích | Ngày Hết Hạn")
 
    total_volume = 0

    for item in inventory:
        parts = item.split("-")

        bag_id = parts[0]
        donor = parts[1]

        if len(parts) == 6:
            blood_type = parts[2] + "-"
            volume = parts[4]
            expiry = parts[5]
        else:
            blood_type = parts[2]
            volume = parts[3]
            expiry = parts[4]

        total_volume += int(volume)

        print(
            f"{bag_id:<6} | "
            f"{donor:<16} | "
            f"{blood_type:<8} | "
            f"{volume} ml".ljust(8) + " | "
            f"{expiry}"
        )

    print("-" * 62)
    print(f"Tổng thể tích máu trong kho: {total_volume} ml.")


def add_blood_bag(inventory):

    print("--- NHẬP TÚI MÁU MỚI ---")

    bag_id = input("Nhập mã túi máu mới: ").strip().upper()

    if len(bag_id) == 0:
        print("Lỗi: Mã túi máu không được để trống!")
        return

    if find_blood_bag(inventory, bag_id) != -1:
        print(f"Lỗi: Mã túi máu {bag_id} đã tồn tại! Vui lòng nhập mã khác.")
        return

    donor = input("Nhập tên người hiến: ").strip().title()

    if len(donor) == 0:
        print("Lỗi: Tên người hiến không được để trống!")
        return

    blood_type = input("Nhập nhóm máu: ").strip().upper()

    volume_input = input("Nhập thể tích (ml): ").strip()

    if not volume_input.isdigit() or int(volume_input) <= 0:
        print("\nLỗi: Thể tích phải là số nguyên lớn hơn 0!")
        return

    expiry = input("Nhập ngày hết hạn (DD/MM/YYYY): ").strip()

    new_bag = "-".join([
        bag_id,
        donor,
        blood_type,
        volume_input,
        expiry
    ])

    inventory.append(new_bag)

    print(f"\nThành công: Đã nhập túi máu {bag_id} vào kho!")


def update_expiry(inventory):

    print("--- GIA HẠN / SỬA NGÀY HẾT HẠN ---")

    bag_id = input("Nhập mã túi máu cần cập nhật: ").strip().upper()

    if len(bag_id) == 0:
        print("Lỗi: Mã túi máu không được để trống!")
        return

    index = find_blood_bag(inventory, bag_id)

    if index == -1:
        print(f"Lỗi: Không tìm thấy túi máu {bag_id} trong kho!")
        return

    new_expiry = input("Nhập ngày hết hạn mới: ").strip()

    parts = inventory[index].split("-")

    if len(parts) == 6:
        parts[5] = new_expiry
    else:
        parts[4] = new_expiry

    inventory[index] = "-".join(parts)

    print(f"Thành công: Đã cập nhật ngày hết hạn cho túi máu {bag_id}!")


def remove_blood_bag(inventory):

    print("--- XUẤT / HỦY TÚI MÁU ---")

    bag_id = input("Nhập mã túi máu cần xuất/hủy: ").strip().upper()

    if len(bag_id) == 0:
        print("Lỗi: Mã túi máu không được để trống!")
        return

    index = find_blood_bag(inventory, bag_id)

    if index == -1:
        print(f"Lỗi: Không tìm thấy túi máu {bag_id} trong kho!")
        return

    inventory.pop(index)

    print(f"Thành công: Đã xuất túi máu {bag_id} khỏi kho!")


def main():
    while True:
        print("\n=== HỆ THỐNG QUẢN LÝ KHO MÁU RIKKEI ===")
        print("1. Xem danh sách túi máu trong kho")
        print("2. Nhập túi máu mới")
        print("3. Gia hạn / Sửa ngày hết hạn")
        print("4. Xuất / Hủy túi máu")
        print("5. Thoát chương trình")
        print("========================================")

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            display_inventory(blood_inventory)

        elif choice == "2":
            add_blood_bag(blood_inventory)

        elif choice == "3":
            update_expiry(blood_inventory)

        elif choice == "4":
            remove_blood_bag(blood_inventory)

        elif choice == "5":
            print("Cảm ơn bác sĩ đã sử dụng hệ thống. Hẹn gặp lại!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")


main()