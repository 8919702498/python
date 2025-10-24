#- Count how many vowels are in the string "Army is learning Python"

x = "Army is learning Python"
v = "aeiouAEIOU"
c =0

for char in x:
	if char in v:
		c = c+1
print(f"number of vowels:{c}")
