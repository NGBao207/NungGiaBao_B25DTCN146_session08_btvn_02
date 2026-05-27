while True :
    print(" ")
    print("+=======================================================+")
    print("|      HỆ THỐNG QUẢN LÝ NỘI DUNG SẢN PHẨM SHOPPEE       |")
    print("+=======================================================+")
    print("| 1. Nhập dữ liệu sản phẩm và xem báo cáo thống kê      |")
    print("| 2. Chuẩn hóa tên shop                                 |")
    print("| 3. Kiểm tra mã giảm giá hợp lệ                        |")
    print("| 4. Tìm kiếm và thay thế từ khóa trong mô tả sản phẩm  |")
    print("| 5. Thoát chương trình                                 |")
    print("+=======================================================+")

    choice = (input("Mời bạn chọn chức năng (1-5): "))
    
    if not choice.isdigit() or int(choice) not in range(1,6):
        print("\nLựa chọn không hợp lệ. Vui lòng chọn lại!")
        continue

    choice = int(choice)

    if choice == 1:
        print("\n=== Nhập dữ liệu sản phẩm ===")

        while True :
            shop = input("Tên shop: ")
            if shop.strip() == "":
                print("Tên shop không được bỏ trống")
            else:
                break

        product_name = input("Tên sản phẩm: ")
            
        while True:
            describe = input("Mô tả sản phẩm: ")
            if describe.strip() == "":
                print("Mô tả sản phẩm không được rỗng")
            else:
                break
        product_category = input("Danh mục sản phẩm: ")
        search = input("Danh sách từ khóa tìm kiếm, cách nhau bởi dấu phẩy: ")

        shop = shop.strip()
        product_name = product_name.strip().title()
        describe = describe.strip()
        product_category = product_category.strip().lower()
        search = search.strip().split()

        print("\n=== Báo cáo thống kê ===")
        print("Tên shop: ",shop)
        print("Tên sản phẩm: ",product_name)
        print("Mô tả: ",describe)
        print("Độ dài mô tả: ",len(describe))
        print("Danh mục sản phẩm: ",product_category)
        print("Danh sách từ khóa: ",search)
        print("Số lượng từ khóa tìm kiếm: ",len(search))
        print("Mô tả sản phẩm chữ thường: ",describe.lower())
        print("Mô tả sản phẩm chữ hoa: ",describe.upper())

    elif choice == 2 :
        while True:

            shop = input("Tên shop: ")
            if shop.strip() == "":
                print("\nTên shop không được để trống")
            else:

                shop_after= shop.strip().lower().replace(" ","-")

                print("\nTên shop ban đầu: ",shop)
                print("Tên shop sau khi được chuẩn hóa:","shop-" + shop_after)
                break

    elif choice == 3:
        while True:
            discount = input("Nhập mã giảm giá: ")

            if discount.strip() == "":
                print("Mã giảm giá không được để trống")
                
            elif len(discount) < 6 or len(discount) > 12 :
                print("Mã giảm giá phải có độ dài từ 6 đến 12 kí tự")

            elif discount != discount.upper():
                print("Mã giảm giá phải được viết hoa toàn bộ")

            elif not discount.isalnum():
                print("Mã giảm giá chỉ được chứa chữ cái và số")

            elif not discount.startswith("SALE"):
                print("Mã giảm giá phải bắt đầu bằng chuỗi SALE")
            else:
                print("\nMã giảm giá hợp lệ")
                break

    elif choice == 4:
        key_find = input("Nhập từ khóa cần tìm: ")
        key_replace = input("Nhập từ khóa thay thế: ")
        count_key_find = describe.count(key_find)

        if key_find not in describe:
            print("Không có từ khóa cần tìm trong mô tả")
        else:
            describe_new = describe.replace(key_find,key_replace)
            print("\nSố lần xuất hiện của từ khóa: ",count_key_find)
            print("Mô tả sau khi thay thế: ",describe_new)

    elif choice == 5:
        print("Thoát chương trình")
        break