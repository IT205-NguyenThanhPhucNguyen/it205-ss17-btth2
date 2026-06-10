product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5"
]
from functools import reduce
product = [pro.split("-") for pro in product_list]

def show_products():
    if len(product_list) == 0:
        print ("Hiện chưa có mặt hàng nào trong danh sách.")
    else:
        print ("--- DANH SÁCH TEM NHÃN ---")
        product = [pro.split("-") for pro in product_list]
        for p in product:
            print (f"Mã: {p[0]:<10} | Tên: {p[1]:<20} | Giá: {int(p[2]):,} VND | Rating: {p[3]}*")


def sort_products():
    if len(product_list) == 0:
        print ("Hiện chưa có mặt hàng nào trong danh sách.")
    else:
        sort_list = product[:]
        sort_list.sort(key=lambda x: (-float(x[3]), int(x[2])))
        print ("--- SẮP XẾP SẢN PHẨM ---")
        print ("Đã sắp xếp thành công! Cập nhật danh sách:")
        for i, value in enumerate (sort_list, start=1):
            print (f"{i}. {"-".join(value)}")


def total_price():
    # total = 0
    # for p in product:
    #     total += int(p[2])
    prices = [int(p[2]) for p in product]
    total = reduce(lambda x, y: x + y, prices) 
    print (f"Tổng giá trị các mặt hàng hiện tại là: {total:,} VND.")


def main():
    while True:
        print ("""
        ============= E-COMMERCE ANALYTICS =============
        1. Hiển thị tem nhãn sản phẩm (format_map & F-String)
        2. Sắp xếp sản phẩm thông minh (sort key)
        3. Tính tổng giá trị kho hàng (reduce)
        4. Đóng hệ thống
        ================================================""")

        choice = input ("Chọn chức năng (1-4): ")
        match choice:
            case "1":
                show_products()
            case "2":
                sort_products()
            case "3":
                total_price()
            case "4":
                print ("Thoát chương trình!")
                break
            case _:
                print ("Lựa chọn không hợp lệ!")
main()