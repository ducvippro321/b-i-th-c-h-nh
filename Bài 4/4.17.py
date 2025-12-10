print("Tran Van Duc")
print("msv:245752021610099")
print("##################################")

def tong_uoc_so(n):
    return sum([i for i in range(1, n) if n % i == 0])

def main():
    try:
        # Nhập số nguyên n từ bàn phím
        n = int(input("Nhập số nguyên n: "))

        # In ra các số nguyên dương nhỏ hơn n có tổng ước số lớn hơn chính nó
        print(f"Các số nguyên dương nhỏ hơn {n} có tổng ước số lớn hơn chính nó:")
        for i in range(1, n):
            if tong_uoc_so(i) > i:
                print(i)
    except ValueError:
        print("Vui lòng nhập một số nguyên.")

if __name__ == "__main__":
    main()
