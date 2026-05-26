branch_names = [
    "Highlands Nhà Thờ",
    "Highlands Bà Triệu",
    "Highlands Nguyễn Du",
    "Highlands Landmark 81",
    "Highlands Trần Hưng Đạo"
]

daily_revenues = [15500000, 28000000, 9200000, 45000000, 11000000]

target_achieved = [True, True, False, True, False]

while True:
    print("===== HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS =====")
    print("1. Hiển thị báo cáo doanh thu tổng hợp")
    print("2. Thống kê chi nhánh Cao nhất / Thấp nhất")
    print("3. Lọc danh sách cơ sở kém (Không đạt chỉ tiêu)")
    print("4. Thoát chương trình")
    print("================================================")

    try:
        choice = int(input("Nhập lựa chọn của bạn (1-4): "))

        if choice == 1:
            print("--- BÁO CÁO DOANH THU TỔNG HỢP ---")
            print(f"{'Tên Cơ Sở':<30} | {'Doanh Thu':<12} | {'Trạng Thái'}")
            print("-" * 65)

            for i in range(len(branch_names)):
                status = "Đạt" if target_achieved[i] else "Không Đạt"

                print(
                    f"{branch_names[i]:<30} | "
                    f"{daily_revenues[i]:<12} | "
                    f"{status}"
                )

            print("-" * 65)
            print(f"=> TỔNG DOANH THU TOÀN VÙNG: {sum(daily_revenues)} VND")

        elif choice == 2:
            max_revenue = max(daily_revenues)
            min_revenue = min(daily_revenues)

            max_index = daily_revenues.index(max_revenue)
            min_index = daily_revenues.index(min_revenue)

            print("--- THỐNG KÊ CƠ SỞ NỔI BẬT ---")
            print(
                f"- Cơ sở có doanh thu CAO NHẤT: "
                f"{branch_names[max_index]} ({max_revenue} VND)"
            )

            print(
                f"- Cơ sở có doanh thu THẤP NHẤT: "
                f"{branch_names[min_index]} ({min_revenue} VND)"
            )

        elif choice == 3:
            failed_branches = []

            for i in range(len(branch_names)):
                if target_achieved[i] == False:
                    failed_branches.append(branch_names[i])

            print("--- DANH SÁCH CƠ SỞ CẦN HỖ TRỢ TRA CỨU ĐƯỢC ---")
            print(failed_branches)

        elif choice == 4:
            print("Hệ thống ghi nhận dữ liệu hoàn tất. Tạm biệt!")
            break

        else:
            print("[Lỗi] Lựa chọn không hợp lệ, vui lòng nhập lại số từ 1 đến 4!")

    except:
        print("[Lỗi] Vui lòng nhập số hợp lệ!")