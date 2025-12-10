print("Tran Van Duc")
print("msv:245752021610099")
print("##################################")

def is_prime(num):
    return num > 1 and all(num % i != 0 for i in range(2, int(num**0.5) + 1))

limit = 1000000
prime_tuple = tuple(num for num in range(2, limit) if is_prime(num))

print(f"Số nguyên tố nhỏ hơn {limit}:")
print(prime_tuple)
