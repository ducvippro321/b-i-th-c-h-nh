print("Tran Van Duc")
print("msv:245752021610099")
#chuong trinh dem so ki tu trong mot ki tu
str= input("Enter a string:")
dict = {}
for n in str:
    keys = dict.keys()
    if n in keys:
        dict[n] +=1
    else:
        dict[n] = 1
print(dict)
