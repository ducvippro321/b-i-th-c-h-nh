print("Tran Van Duc")
print("msv:245752021610099")
print("##################################")


# Nhập dãy các từ từ bàn phím, tách chúng thành danh sách
word_list = input("Nhập dãy các từ, cách nhau bằng dấu cách: ").split()

# Tìm và in ra từ dài nhất và mọi từ có cùng độ dài nhất
if word_list:
    max_length = max(len(word) for word in word_list)
    longest_words = [word for word in word_list if len(word) == max_length]
    print("Từ dài nhất trong dãy:", longest_words[0])
    print("Các từ có cùng độ dài nhất:", ", ".join(longest_words))
else:
    print("Không có từ nào trong dãy.")
