while True:
    try:
        n = int(input("Nhap vao mot so nguyen duong N: "))
        if n > 0:
            break
        else:
            print("Khong hop le! Vui long nhap so nguyen duong (N > 0).")
    except ValueError:
        print("Khong hop le! Vui long nhap mot so nguyen.")

tong = sum(range(1, n + 1))
print(f"Tong tu 1 den {n} la: {tong}")

if tong % 2 == 0:
    print(f"{tong} la so chan.")
else:
    print(f"{tong} la so le.")
