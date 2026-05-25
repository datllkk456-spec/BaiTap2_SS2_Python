# PHÂN TÍCH LỖI

# Sai toán tử logic:
# Chương trình dùng OR.
#
# OR chỉ cần 1 điều kiện đúng là đủ.
# AND phải đúng cả 2 điều kiện.

# Test:
# donor_age = 16
# donor_weight = 55
#
# 16 > 18 -> False
# 55 > 50 -> True
#
# False or True -> True
#
# Hệ thống báo ĐỦ ĐIỀU KIỆN dù chưa đủ tuổi.


# SỬA LỖI

print("--- BLOOD DONOR SCREENING SYSTEM ---");

donor_age = int(input("Enter donor's age: "));
donor_weight = float(input("Enter donor's weight (kg): "));

# Kiểm tra đúng logic
if (donor_age >= 18 and donor_weight >= 50):
    print("Result: ĐỦ ĐIỀU KIỆN hiến máu.");

else:
    print("Result: KHÔNG ĐỦ ĐIỀU KIỆN.");

    if (donor_age < 18):
        print("- Lý do: Chưa đủ tuổi.");
    if (donor_weight < 50):
        print("- Lý do: Cân nặng dưới 50kg.");