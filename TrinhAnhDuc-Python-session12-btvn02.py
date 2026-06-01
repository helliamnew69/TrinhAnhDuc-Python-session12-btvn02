# ==============================
# HỆ THỐNG QUẢN LÝ SỔ TIẾT KIỆM TECHBANK
# ==============================

saving_accounts = [
    {
        "account_id": "STK001",
        "customer_name": "Nguyễn Văn An",
        "balance": 50000000,
        "term_months": 6,
        "interest_rate": 6.5,
        "status": "active"
    },
    {
        "account_id": "STK002",
        "customer_name": "Trần Thị Bình",
        "balance": 120000000,
        "term_months": 12,
        "interest_rate": 7.2,
        "status": "active"
    }
]


# Hàm tìm sổ tiết kiệm theo mã
def find_account(account_id):
    for account in saving_accounts:
        if account["account_id"] == account_id:
            return account
    return None


while True:

    print("\n===== HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK =====")
    print("1. Xem danh sách sổ tiết kiệm")
    print("2. Mở sổ tiết kiệm mới")
    print("3. Cập nhật thông tin sổ tiết kiệm")
    print("4. Tất toán sổ tiết kiệm")
    print("5. Tính lãi dự kiến khi đến hạn")
    print("6. Kiểm tra điều kiện rút trước hạn")
    print("7. Thoát chương trình")

    choice = input("Nhập lựa chọn: ").strip()

    # ==========================
    # Chức năng 1
    # ==========================
    if choice == "1":

        if len(saving_accounts) == 0:
            print("Danh sách sổ tiết kiệm hiện đang trống")
        else:
            print("\nDanh sách sổ tiết kiệm:")

            for index, account in enumerate(saving_accounts, start=1):

                print(
                    f"{index}. Mã sổ: {account['account_id']} | "
                    f"Khách hàng: {account['customer_name']} | "
                    f"Số tiền gửi: {account['balance']} | "
                    f"Kỳ hạn: {account['term_months']} tháng | "
                    f"Lãi suất: {account['interest_rate']}%/năm | "
                    f"Trạng thái: {account['status']}"
                )

    # ==========================
    # Chức năng 2
    # ==========================
    elif choice == "2":

        account_id = input(
            "Nhập mã sổ tiết kiệm: "
        ).strip().upper()

        customer_name = input(
            "Nhập tên khách hàng: "
        ).strip()

        if customer_name == "":
            print("Tên khách hàng không được để trống")
            continue

        if find_account(account_id):
            print("Mã sổ tiết kiệm đã tồn tại!")
            continue

        try:
            balance = int(input("Nhập số tiền gửi: "))
            term_months = int(input("Nhập kỳ hạn gửi (tháng): "))
        except ValueError:
            print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
            continue

        if balance <= 0 or term_months <= 0:
            print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
            continue

        try:
            interest_rate = float(
                input("Nhập lãi suất năm: ")
            )
        except ValueError:
            print("Lãi suất không hợp lệ!")
            continue

        if interest_rate <= 0:
            print("Lãi suất không hợp lệ!")
            continue

        saving_accounts.append(
            {
                "account_id": account_id,
                "customer_name": customer_name,
                "balance": balance,
                "term_months": term_months,
                "interest_rate": interest_rate,
                "status": "active"
            }
        )

        print("Mở sổ tiết kiệm thành công!")

    # ==========================
    # Chức năng 3
    # ==========================
    elif choice == "3":

        account_id = input(
            "Nhập mã sổ tiết kiệm cần cập nhật: "
        ).strip().upper()

        account = find_account(account_id)

        if account is None:
            print("Không tìm thấy mã sổ tiết kiệm!")
            continue

        if account["status"] == "closed":
            print("Không thể cập nhật sổ tiết kiệm đã tất toán!")
            continue

        customer_name = input(
            "Nhập tên khách hàng mới: "
        ).strip()

        if customer_name == "":
            print("Tên khách hàng không được để trống")
            continue

        try:
            balance = int(input("Nhập số tiền gửi mới: "))
            term_months = int(
                input("Nhập kỳ hạn mới (tháng): ")
            )
        except ValueError:
            print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
            continue

        if balance <= 0 or term_months <= 0:
            print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
            continue

        try:
            interest_rate = float(
                input("Nhập lãi suất năm mới: ")
            )
        except ValueError:
            print("Lãi suất không hợp lệ!")
            continue

        if interest_rate <= 0:
            print("Lãi suất không hợp lệ!")
            continue

        account["customer_name"] = customer_name
        account["balance"] = balance
        account["term_months"] = term_months
        account["interest_rate"] = interest_rate

        print("Cập nhật sổ tiết kiệm thành công!")

    # ==========================
    # Chức năng 4
    # ==========================
    elif choice == "4":

        account_id = input(
            "Nhập mã sổ tiết kiệm cần tất toán: "
        ).strip().upper()

        account = find_account(account_id)

        if account is None:
            print("Không tìm thấy mã sổ tiết kiệm")
            continue

        account["status"] = "closed"

        print("Tất toán sổ tiết kiệm thành công!")

    # ==========================
    # Chức năng 5
    # ==========================
    elif choice == "5":

        account_id = input(
            "Nhập mã sổ tiết kiệm cần tính lãi: "
        ).strip().upper()

        account = find_account(account_id)

        if account is None:
            print("Không tìm thấy mã sổ tiết kiệm")
            continue

        if account["status"] == "closed":
            print(
                "Không thể thao tác với sổ tiết kiệm đã tất toán"
            )
            continue

        interest = (
            account["balance"]
            * account["interest_rate"]
            / 100
            * account["term_months"]
            / 12
        )

        total = account["balance"] + interest

        print(f"Tiền lãi dự kiến: {interest:,.0f}")
        print(f"Tổng tiền nhận: {total:,.0f}")

    # ==========================
    # Chức năng 6
    # ==========================
    elif choice == "6":

        account_id = input(
            "Nhập mã sổ tiết kiệm cần kiểm tra: "
        ).strip().upper()

        account = find_account(account_id)

        if account is None:
            print("Không tìm thấy mã sổ tiết kiệm")
            continue

        if account["status"] == "closed":
            print(
                "Không thể thao tác với sổ tiết kiệm đã tất toán"
            )
            continue

        try:
            actual_months = int(
                input("Nhập số tháng thực gửi: ")
            )
        except ValueError:
            print("Số tháng thực gửi không hợp lệ!")
            continue

        if actual_months <= 0:
            print("Số tháng thực gửi không hợp lệ!")
            continue

        # Rút trước hạn
        if actual_months < account["term_months"]:

            applied_rate = 0.5

            print("Khách hàng rút trước hạn")
            print("Áp dụng lãi suất: 0.5%/năm")

        else:

            applied_rate = account["interest_rate"]

            print("Khách hàng đủ điều kiện hưởng lãi đúng hạn")
            print(
                f"Áp dụng lãi suất: {applied_rate}%/năm"
            )

        interest = (
            account["balance"]
            * applied_rate
            / 100
            * actual_months
            / 12
        )

        total = account["balance"] + interest

        print(f"Tiền lãi thực nhận: {interest:,.0f}")
        print(f"Tổng tiền thực nhận: {total:,.0f}")

    # ==========================
    # Chức năng 7
    # ==========================
    elif choice == "7":

        print("Thoát chương trình.")
        break

    # ==========================
    # Menu không hợp lệ
    # ==========================
    else:

        print(
            "Lựa chọn không hợp lệ, vui lòng nhập lại"
        )