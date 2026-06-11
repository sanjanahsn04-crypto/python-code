a=121
if str(a)==str(a)[::-1]:
	print(a,"its palindrome")
else:
	print(a,"its not palindrome")


positive=[]
negative=[]
zero=[]

for i in range(-25,26):
	if i>0:
		positive.append(i)
	elif i==0:
		zero.append(i)
	else:
		negative.append(i)

print("positive:", positive)
print("negative:", negative)
print("zero:", zero)
