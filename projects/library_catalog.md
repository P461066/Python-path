## Library Catalog Pseudocode
> Objective
> The library should be able to keep record of the book read and book to read, The record should record book information by Author,name of the book, the genre and the year the book was released.

## Library Catalog Development checklist

## 1. The menu/Option tab 
- [x] Print a clear head and banner 
- [x]  Display numbered menu option (View, Add, Search, and Remove )
- [x] Get user input stripped() to navigate through the option 
- [ ] Return user choice and take them to that option

## 2. View option 
- [x] Start with the a header and and display the option that it is 
- [x] First get which option wants to open between the books read and the wish list use choice = input to capture the choice
- [x] Display Book by Name of the book, Author , genre and year it was released 
- [ ] Display the amount of book in the catalog at the end or top
- [x] If the catalog is empty it should display a message that the catalog is empty and suggest that the user add the book read
- [x] With another option for books the user wishes to read

## 3. Add 
- [x] It will start with getting user input for what he/she wants to add a book 
- [x] Then getting user input from Book name, Author, genre and year of release 
- [x] And it will ask the user is it books read or wish list 
- [x] After getting the input it will add the book to the selected option 
- [x] it will keep count of book in each dictionary/catalog 

## 4. Search 
- [x] This search will have 2 options to search into 
- [ ] The search should welcome with where to search, The BOOKS READ or WISH LIST
- [ ] Get user input for the books he/she wants to search 
- [ ] After the selection where to search it will display the books in that dictionary with the name of the dictionary where the search was done 

## 5. Remove
- [ ] Get user input .strip() .capitalize() 
- [ ] After display the name of the book and ask the user where to search for that book 
- [ ] If the book is in books read it should confirm if the user wants to .pop() it 
- [ ] If the book is in the wish list it should ask the user 2 options to delete it or add it in the books read

## 6. Exit
- [ ] If selected it should close the program 
