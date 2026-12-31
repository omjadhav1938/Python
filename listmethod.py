# l = [10,"abc",10.3,"10.3",10]
# print(l)
# print(len(l))
# print(l[0])
# a=l[0]
# print(type(a))
# print(type(l[0]))

# l[0]=100
# l.insert(0,100)
# l.append([100,200])
# l.extend([55,96])
# l.append("hello")
# l.extend("hello")
# print(l)

# l = [10,"abc",10.3,"10.3",10]
# l.pop(2)
# print(l)
# l.remove("abc")
# l.remove(10)
# print(l)

# x=l.copy()
# print(x)
# l.clear()
# print(l)

# l = [100,89,["python","java",["10.3",90],"xy"],900]
# # print(len(l))
# # print(l[2][1])
# print(l[2][2][0][1])

l=[98,["hello","today"],["now","good",["bad",90,"std"]],"easy","new",89]
print(l)
# day
print(l[1][1][2:])

# good day
print(l[2][1],l[1][1][2:])

# dts new 98
print(l[2][2][2][::-1],l[3],l[0])

# now doog dab
print(l[2][0],l[2][1][::-1],l[2][2][0][::-1])

# 98,90,89
print(l[0],l[2][2][1],l[5])

# TODAY NOW
print(l[1][1].upper(), l[2][0].upper())

