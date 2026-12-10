import math

n = int(input("Nhap vao mot so nguyen N: "))

if n < 2:
    print(f"{n} khong phai la so nguyen to.")
else:
    la_nguyen_to = True
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            la_nguyen_to = False
            break
    if la_nguyen_to:
        print(f"{n} la so nguyen to.")
    else:
        print(f"{n} khong phai la so nguyen to.")
