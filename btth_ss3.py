
tiep_tuc = "y"
while tiep_tuc == "y":
    so_luong = int(input("Nhập số lượng nhân viên: "))
    for i in range(1, so_luong + 1):
        print(f"\nNhân viên {i}")
        
        ten = input("Tên nhân viên: ")
        so_ngay = int(input("Số ngày đi làm: "))
        
        print("Thông tin nhân viên:")
        print(f"Tên: {ten}")
        print(f"Số ngày đi làm: {so_ngay}")
        
        if so_ngay < 20:
            print("Cần cải thiện chuyên cần")
        else:
            print("Nhân viên chuyên cần tốt")
            
    print()

    tiep_tuc = input("Tiếp tục chương trình? (y/n): ").strip().lower()
    
    if tiep_tuc == "y":
        print()

print("Chương trình kết thúc")