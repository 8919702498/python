num=153
original=num
digits=len(str(num))

total = 0
while num!=0:
	last = num%10
	total = total+last **digits
	num //=10
if(total==original):
	print("armstrong number")
else:
	print("not")
