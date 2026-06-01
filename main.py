while True:
    print("+================================================+")
    print("|        HỆ THỐNG QUẢN LÝ NỘI DUNG TIKTOK        |")
    print("+================================================+")
    print("|  1. Nhập và phân tích thông tin video          |")
    print("|  2. Chuẩn hóa tên tài khoản                    |")
    print("|  3. Kiểm tra tích hợp lệ của hashtag           |")
    print("|  4. Tìm kiếm và thay thế từ khóa trong mô tả   |")
    print("|  5.Thoát chương trình                          |")
    print("+=================================================")

    choice = input("> Mời bạn chọn chức năng (1-5): ")

    match choice:
        case "1":
            account_name = input("Nhập tên tài khoản người đăng video: ").strip()
            title = input("Nhập tiêu đề video: ").strip().title()
            describe = input("Nhập mô tả video: ").strip()
            hashtag_list = input("Nhập danh sách hashtag (cách nhau bởi dấu phẩy): ").strip()

            quantity_describe = describe.split(" ")
            quantity_hashtag_list = hashtag_list.split(",")
            hashtag_list_standardization = "".join(quantity_hashtag_list) 

            print(f"Tên tài khoản: {account_name}")
            print(f"Tiêu đề: {title}")
            print(f"Mô tả: {describe}")
            print(f"Độ dài mô tả: {len(describe)}")
            print(f"Số lượng từ trong mô tả video: {len(quantity_describe)}")
            print(f"Danh sách hashtag: {hashtag_list_standardization}")
            print(f"Số lượng hashtag: {len(quantity_hashtag_list)}")
            print(f"Mô tả video được chuyển toàn bộ sang chữ thường: {describe.lower()}")
            print(f"Mô tả video được chuyển toàn bộ sang chữ hoa: {describe.upper()}")
        case "2":
            print(f"Tên tài khoản ban đầu: {account_name}")
            print(f"Tên tài khoản sau khi chuẩn hóa: {"@" + account_name.lower()}")
        case "3":
            hashtag = input("Nhập hashtag cần kiểm tra: ")

            if (hashtag == ""):
                print("Hashtag không được rỗng")
            elif (not hashtag.startswith("#")):
                print("Hashtag phải bắt đầu bằng ký tự #")
            elif (" " in hashtag):
                print("Hashtag không được chứa khoảng trắng")
            elif (len(hashtag) < 2):
                print("Hashtag phải có ít nhất 2 ký tự, bao gồm cả ký tự #")
            elif (hashtag[1:].replace("_","").isalnum()):
                print("Hashtag chỉ nên sử dụng chữ cái, chữ số hoặc dấu gạch dưới sau ký tự #")
            else:
                print("Hashtag hợp lệ")

                if hashtag_list:
                    hashtag_list += "," + hashtag
                else:
                    hashtag_list = hashtag

                print("Danh sách hashtag hiện tại:")
                print(hashtag_list)
                
        case "4":
            find_word = input("Nhập từ khóa cần tìm: ")
            count_word = describe.count(find_word)
            if (count_word > 0):
                alternative_keywords = input("Nhập từ khóa thay thế: ")
                describe = describe.replace(find_word, alternative_keywords)
                print(f"Từ khóa sau khi thay thế: {describe}")
                print(f"Số lần xuất hiện từ khóa: {count_word}")
            else:
                print("Từ khóa không tìm thấy")
        case "5":
            print("Thoát chương trình")
            break
        case _:
            print("Lỗi: Lựa chọn không hợp lệ")