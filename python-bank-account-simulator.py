#Bank account simulator

from getpass import getpass
users={}
while True:
	print("1)Add users:")
	print("2)Withdraw:")
	print("3)View balance:")
	print("4)Transfer Money:")
	print("5)Exit:")
	ch=input("Choose:")
	if ch=="1":
		Card=getpass("Enter the Card number:")
		pwd=getpass("Enter the password:")
		print("Received!")
		balance=int(input("Enter the balance:"))
		users[Card]={"Password":pwd,"Balance":balance}
		print("User saved!")
		
	if ch=="2":
		card=getpass("Enter the Card number:")
		if card in users:
			password=getpass("Enter the password")
			if password==users[card]["Password"]:
				money=int(input("Enter the money:"))
				if money<=users[card]["Balance"]:
					users[card]["Balance"]-=money
					print("Money withdrawn succesfully!")
				else:
					print("No money!")
			else:
				print("Wrong password!!")
		else:
			print("Card doesnt exist!!")
	if ch=="3":
			card=getpass("Enter the card number:")
			if card in users:
				password=getpass("Enter the password:")
				if password==users[card]["Password"]:
					print("Balance is",users[card]["Balance"])
				else:
					print("Wrong password!!")
			else:
				print("Card does'nt exist!!")
	if ch=="4":
				card=getpass("Enter the card number:")
				if card in users:
					password=getpass("Enter the password:")
					if password==users[card]["Password"]:
						money=int(input("Enter how much money need to be transferred:"))
						if money<=users[card]["Balance"]:
							transferred_card=input("Enter the card number:")
							users[card]["Balance"]-=money
							print("Money transferrred!")
						else:
							print("Insufficient balance!")
					else:
						print("Wrong password!")
				else:
					print("Card doesnt exist!!")
	if ch=="5":
				print("Thank you!!")
				break
				
