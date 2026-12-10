#!/bin/bash

FILE=~/nguyenvanduy_2400117/Linux/baiso1/tonghop.csv

echo -n "Nhap vao mot tu can tim: "
read tu

solan=$(grep -o -w "$tu" "$FILE" | wc -l)

if [ "$solan" -eq 0 ]; then
    echo "file tonghop.scv khong chua tu do"
else
    echo "Tu '$tu' xuat hien $solan lan trong file tonghop.csv"
fi
