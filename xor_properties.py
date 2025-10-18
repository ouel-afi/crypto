word1 = bytes.fromhex("a6c8b6733c9b22de7bc0253266a3867df55acde8635e19c73313")
word2 = bytes.fromhex("37dcb292030faa90d07eec17e3b1c6d8daf94c35d4c9191a5e1e")
word3 = bytes.fromhex("c1545756687e7573db23aa1c3452a098b71a7fbf0fddddde5fc1")
word4 = bytes.fromhex("04ee9855208a2cd59091d04767ae47963170d1660df7f56f5faf")

for a, b, c in zip(word1, word3, word4):
	flag = a ^ b ^ c
	print(chr(flag))

#Commutative means that the order of the XOR operations is not important.
#Associative means that a chain of operations can be carried out without order (we do not need to worry about brackets).
#The identity is 0, so XOR with 0 "does nothing",
#and lastly something XOR'd with itself returns zero. 