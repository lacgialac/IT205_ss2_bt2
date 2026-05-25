age = int(input(" Nhập tuổi của bạn: "))
weight = float(input (" Nhập cân nặng của bạn (kg): "))

if age >=18 and weight >=50 :
    print(" Bạn đủ điều kiện hiến máu.")
else:
    print(" Bạn không đủ điều kiện hiến máu.")
    # code củ lỗi vì dùng or thay vì and 