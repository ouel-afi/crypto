a = 66528
b = 52920
r = 1

if a < b:
	a, b = b, a
while r != 0:
	r = a % b
	a = b
	b = r
print(a)