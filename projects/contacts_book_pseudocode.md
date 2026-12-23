---
# Tags: [#python  , #pseudocode , #cli , #projects ]

---
# Contact Book Pseudocode 
> Objective 
> A terminal based Contact Book that store names, phones, emails, and addresses using nested dictionaries. 

---
# Contact Book - Development checklist 

## 1. Welcome menu
- [x] Print a clear banner/header for the contact book
- [x] Display numbered menu options (1:View, 2:Add, 3: Search , 4:Remove, 5:Exit )
- [x] Capture user input 
- [x] Return user choice stripped()
## 2. View menu option  
- [x] Check if contact book is empty
- [x] If empty display the text and suggest to save new contact or exit the option
- [x] If not empty loop through contacts and display contact names, contact numbers and emails if it has emails(optional)
## 3. Search 
- [x] Takes user input for contact name 
- [x] Go through contacts and display contact name information 
- [x] If the user input(contact name) doesn't exist it should notify the user  and suggest to add new contact 
## 4. Add contacts 
- [x] Get user input for name with a text saying enter new contact store it in the contacts_book as the main key in the dictionary 
- [x] After getting user name get user phone number and store it as a key in nested dictionary under name because it is the main key in the contacts book dictionary
- [x] Followed by email which will be optional to store and it should say it in the text that it is optional and if no email for the contact name use "continue"
- [x] After getting info about the new contact display it on the screen 

## 5. Remove 
 - [x] Get user input for contact name
 - [x] Pull out contact name information user put in 
 - [x] Ask user if he/she is sure to pop contact information
 - [x] If YES pop contact information if NO keep user information 
 - [x] If contact name not found print contact name not found 

## 6. Exit
- [x] This will take you to the menu that welcomes you to the menu tab`
- [x] So it just asks the user if he/she is sure to take you back
- [x] create the menu bar fast

## The welcome menu
- [ ] It should start with the boarders 
- [ ] It should include the the functions and for every option choose it should take you back to the option 
- [ ] 
