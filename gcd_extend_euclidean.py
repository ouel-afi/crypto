s0, s1 = 1, 0
t0, t1 = 0, 1
r0, r1 = 26513, 32321
q = 0
if r0 < r1:
	r0, r1 = r1, r0
a0, a1 = r0, r1 
while r1 != 1:
	q = r0 // r1
	r1, r0 = r0 - q * r1, r1
	s1, s0 = s0 - q * s1, s1
	t1, t0 = t0 - q * t1, t1

print(s1)
print(t1)