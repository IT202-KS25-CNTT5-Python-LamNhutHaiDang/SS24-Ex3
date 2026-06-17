import re

class MemberCard:
    # Class Attribute: Tỷ giá quy đổi chung toàn hệ thống
    point_value_vnd = 1000

    def __init__(self, card_id, name):
        self.card_id = card_id
        self.name = name
        # Instance Attributes bảo mật: Điểm và Hạng thẻ
        self.__points = 0
        self.__tier = "Standard"

    # Getters để đọc dữ liệu bảo mật
    @property
    def points(self):
        return self.__points

    @property
    def tier(self):
        return self.__tier

    # Static Method: Kiểm tra định dạng thẻ (Bẫy 2)
    @staticmethod
    def is_valid_card_id(card_id):
        # Yêu cầu: Bắt đầu bằng RC và theo sau là đúng 2 chữ số (VD: RC01, RC99)
        # Sử dụng Regex để kiểm tra chính xác tuyệt đối
        pattern = r'^RC\d{2}$'
        return bool(re.match(pattern, card_id))

    # Instance Method: Tích điểm và thăng hạng
    def earn_points(self, bill_amount):
        if bill_amount <= 0:
            print("Số tiền hóa đơn không hợp lệ!")
            return

        points_earned = int(bill_amount // 10000)
        self.__points += points_earned
        
        print(f"\nKhách hàng: {self.name}")
        print(f"Hóa đơn: {bill_amount:,.0f} VNĐ")
        print(f"Số điểm được tích: {points_earned}")
        print(f"Tổng điểm hiện tại: {self.__points}")

        # Logic tự động thăng hạng
        if self.__points >= 100 and self.__tier == "Standard":
            self.__tier = "VIP"
            print("\nChúc mừng! Khách hàng đã được nâng hạng lên VIP.")
        
        print(f"Hạng thẻ hiện tại: {self.__tier}")

    # Instance Method: Tiêu điểm (Bẫy 3)
    def redeem_points(self, points_to_use):
        if points_to_use <= 0:
            print("\nSố điểm muốn tiêu phải lớn hơn 0.")
            return False
            
        if points_to_use > self.__points:
            print("\nKhông thể đổi điểm!")
            print("Số điểm muốn sử dụng vượt quá số điểm hiện có.")
            print(f"Điểm hiện tại của khách: {self.__points}")
            print("Điểm cũ được giữ nguyên.")
            return False

        # Thực hiện trừ điểm
        self.__points -= points_to_use
        discount_amount = points_to_use * MemberCard.point_value_vnd
        
        print(f"\nĐã trừ {points_to_use} điểm.")
        print(f"Khách hàng được giảm giá {discount_amount:,.0f} VNĐ vào hóa đơn!")
        print(f"Số điểm còn lại: {self.__points}")
        print(f"Hạng thẻ hiện tại: {self.__tier}")
        return True

    # Class Method: Cập nhật tỷ giá hệ thống
    @classmethod
    def update_point_value(cls, new_value):
        if new_value > 0:
            cls.point_value_vnd = new_value
            print("\nCập nhật tỷ giá thành công!")
            print(f"Tỷ giá mới: 1 điểm = {cls.point_value_vnd:,.0f} VNĐ")
        else:
            print("Tỷ giá phải lớn hơn 0.")


# ==========================================
# MAIN FLOW (LUỒNG ĐIỀU KHIỂN CONSOLE)
# ==========================================
def main():
    cards_database = []

    while True:
        print("\n===== HỆ THỐNG THẺ THÀNH VIÊN RIKKEI COFFEE =====")
        print("1. Xem danh sách thẻ thành viên")
        print("2. Đăng ký thẻ mới")
        print("3. Khách mua hàng (Tích điểm)")
        print("4. Khách dùng điểm (Đổi ưu đãi)")
        print("5. Cập nhật tỷ giá quy đổi điểm (Hệ thống)")
        print("6. Thoát chương trình")
        print("======================================================")
        
        choice = input("Chọn chức năng (1-6): ")

        if choice == '1':
            print("\n--- DANH SÁCH THẺ THÀNH VIÊN ---")
            if not cards_database:
                print("Chưa có thẻ nào trong hệ thống.")
            else:
                for idx, card in enumerate(cards_database, 1):
                    # Sử dụng property (card.points, card.tier) để lấy thông tin
                    print(f"{idx}. Mã: {card.card_id} | Tên: {card.name:<15} | Điểm: {card.points:<3} | Hạng: {card.tier}")

        elif choice == '2':
            print("\n--- ĐĂNG KÝ THẺ THÀNH VIÊN MỚI ---")
            card_id = input("Nhập mã thẻ: ").strip()
            
            # Check trùng lặp mã thẻ
            if any(card.card_id == card_id for card in cards_database):
                print("\nMã thẻ đã tồn tại trong hệ thống!\nVui lòng kiểm tra lại.")
                continue

            # Check format bằng Static Method
            if not MemberCard.is_valid_card_id(card_id):
                print("\nMã thẻ không hợp lệ! Vui lòng nhập định dạng 'RC' + 2 chữ số (VD: RC01).")
                continue

            name = input("Nhập tên khách hàng: ").strip()
            
            # Khởi tạo Object và lưu vào database
            new_card = MemberCard(card_id, name)
            cards_database.append(new_card)
            
            print("\nĐăng ký thẻ thành viên thành công!")
            print(f"Mã thẻ: {new_card.card_id}")
            print(f"Tên khách hàng: {new_card.name}")
            print(f"Điểm ban đầu: {new_card.points}")
            print(f"Hạng thẻ: {new_card.tier}")

        elif choice == '3':
            print("\n--- KHÁCH MUA HÀNG - TÍCH ĐIỂM ---")
            card_id = input("Nhập mã thẻ: ").strip()
            
            # Tìm thẻ trong database
            target_card = next((card for card in cards_database if card.card_id == card_id), None)
            
            if target_card:
                try:
                    bill_amount = float(input("Nhập tổng tiền hóa đơn: "))
                    target_card.earn_points(bill_amount)
                except ValueError:
                    print("Lỗi: Số tiền nhập vào không hợp lệ!")
            else:
                print("Không tìm thấy mã thẻ trong hệ thống!")

        elif choice == '4':
            print("\n--- KHÁCH DÙNG ĐIỂM - ĐỔI ƯU ĐÃI ---")
            print(f"Tỷ giá hiện tại là: 1 điểm = {MemberCard.point_value_vnd:,.0f} VNĐ")
            card_id = input("Nhập mã thẻ: ").strip()
            
            target_card = next((card for card in cards_database if card.card_id == card_id), None)
            
            if target_card:
                try:
                    points_to_use = int(input("Nhập số điểm muốn sử dụng: "))
                    target_card.redeem_points(points_to_use)
                except ValueError:
                    print("Lỗi: Số điểm nhập vào phải là số nguyên!")
            else:
                print("Không tìm thấy mã thẻ trong hệ thống!")

        elif choice == '5':
            print("\n--- CẬP NHẬT TỶ GIÁ QUY ĐỔI ĐIỂM ---")
            print(f"Tỷ giá hiện tại: 1 điểm = {MemberCard.point_value_vnd:,.0f} VNĐ")
            try:
                new_rate = int(input("Nhập tỷ giá mới cho 1 điểm: "))
                # Gọi Class Method
                MemberCard.update_point_value(new_rate)
            except ValueError:
                print("Lỗi: Tỷ giá nhập vào phải là số nguyên!")

        elif choice == '6':
            print("\nCảm ơn bạn đã sử dụng hệ thống thẻ thành viên Rikkei Coffee!")
            break

        else:
            print("\nLựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 6.")

# Chạy chương trình
if __name__ == "__main__":
    main()