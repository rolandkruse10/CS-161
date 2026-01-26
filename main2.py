x = 18
y = 0b1011
z = 0xA3
w = x + y + z
print("The sum of w is", w)
print(y, z)
print(x, bin(x), hex(x))
#x=1.825 does not work in this context because bin() and hex() work on integers and not a "float."