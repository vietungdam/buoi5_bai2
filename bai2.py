# Chương trình ban đầu duyệt vòng lặp ngoài theo tháng, vòng lặp trong theo chi nhánh
#  → dữ liệu hiển thị sai thứ tự.

# Yêu cầu nghiệp vụ: phải gom đủ 3 tháng của một chi nhánh trước, rồi mới sang chi nhánh khác.

# Duyệt từng chi nhánh
for branch in range(3):

    # Reset tổng học viên cho từng chi nhánh
    total_students = 0

    for classroom in range(3):
        students = int(
            input(
                f"Nhập số học viên Chi nhánh {branch + 1}, lớp {classroom + 1}: "
            )
        )

        total_students += students

    print(
        f"Chi nhánh {branch + 1}: "
        f"{total_students} học viên"
    )