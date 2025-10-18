data = bytes.fromhex("9cf6c0f8d2be06ab804a16c579b784080966c33f5d0a2169b85b61e5f47233d3945f03e3950e4c51613c84afc6300f1bc9d0578fdfce9311959bcc04")
nums = list(data)
key = [236, 129, 174, 214, 177, 209, 106, 199, 229, 45, 115, 190]
i = 0
while i < len(nums):
	print(chr(nums[i]))
	i+=1
# while i < len(nums):
# 	print(chr(nums[i] ^ key[i % len(key)]))
# 	i += 1