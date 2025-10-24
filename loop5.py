#- Keep asking the user for input until they type "exit".



while True:
	x=input("enter a text:")
	if x == "exit":
		print("you entered exit")
		break;
	print(f"you entered:{x}")
