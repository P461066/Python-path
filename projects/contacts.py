def welcome_menu():
	print("n\==============================")
	print("CONTACT BOOK")
	print("n\==============================")
	print("1.View Contacts")
	print("2.Add new contact")
	print("3.Search contact")
	print("4.Remove contact")
	print("5.Exit")
	
	choice = int(input("Select option between (1-5):"))
	return choice.strip()
	if choice == 1:
		view_contact(contact_book)
	elif choice == 2:
		search(contact_book)
	elif choice == 3:
		add(contact_book)
	elif choice == 4
		remove(contact_book)
    elif choice == 5:
		print('Bye!')
		break
	else:
		print('Option does not exist')
	
	
def view_contact(contact_book):
	if len(contact_book) == 0 :
		return "Contact Book empty add new contact!"
		
	else:
		for name, info in contact_book.items():
			print('====================')
			email = info.get("email")
			print(f"Contact Name: {name}")
			phone_number = info.get("phone_number")
			print(f"Contact Number: {phone_number}")
			print('====================')
			if email:
				print(f"Email: {email}")
		
			else:
					print("No Email")
			
			
def search(contact_book):
	name = input("Enter contact name: ").capitalize()
	if name in contact_book:
		info = contact_book[name]
		email = contact_book['email'].get("email")
		print(f"Contact name: {name}")
		print(f"Contact Number: {phone_number}")
		print(f"Email: {email}")
		
	else:
		print(f"Contact Name: '{name}' does not exist")
		
		
def add(contact_book):
	name = input('Enter new contact name: ').strip().capitalize()
	new_number = str(input('Enter Contact number: ')).strip
	new_email = input('Enter contact email: ')
	contact_book[name] = {'phone_number' : new_number , 'email' : new_email}
	print(f'Added {name} - {new_number} - {new_email}')
	print(f'Added {name}')
	
	
	
	
def remove(contact_book):
	name = input("Enter contact name: ").strip().lower()
	if name in contact_book:
		info = contact_book[name]
		print(f"Contact name: {name}")
		phone_number = info.get('phone_number')
		print(f"Contact Number: {phone_number}")
		email = info.get("email")
		print(f'Email: {email}')
		print("========================")
		follow_up = input("Are you sure? Yes/NO").strip().lower()
		if follow_up == Yes:
			contacts.pop(name)
			return f'Contact name {name} popped!'
		
		else:
			return f'Contact name "{name}" not deleted!'
		
	else:
		return "Contact name not found"


	
		
		
	
