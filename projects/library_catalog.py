def remove(wishlist, books_read):
    print('*' * 30)
    print('1.Books read'.center(20))
    print('2.Wishlist'.center(20))
    option = input('Please select option 1-2: ').strip()
    print('*' * 30)
    if option == '1':
        print('WELCOME TO BOOKS READ'.center(20))
        book = input('Enter book name you want to delete: ').strip().capitalize()
        if book in books_read:
            info = books_read[book]
            print(f'Book name: {book}')
            print(f'Book Author: {info.get("Author") or "Not disclosed"}')
            print(f"Book Genre: {info.get('Genre') or 'Not disclosed'}")
            print(f"Year of release: {info.get('Year') or 'Not disclosed'}")
            option = input("Are you sure:('Y/N') ").strip().capitalize()
            if option == 'Y':
                books_read.pop(book)
                return f'Book name: {book} has been removed!'
            return f'Book name: {book} still saved!'
        else:
            return f'Book name: {book}  not found!'
    elif option == '2':
        print('WELCOME TO WISHLIST'.center(20))
        book = input('Enter book name you want to delete: ').strip().capitalize()
        if book in wishlist:
            info = wishlist[book]
            print('`' * 30)
            print('1.Delete book')
            print('2.Add book to books read')
            todo = input('Please select option 1-2: ').strip()
            if todo == '1':
                 print('*' * 30)
                 print(f'Book name: {book}')
                 print(f'Book Author: {info.get("Author") or "Not disclosed"}')
                 print(f'Book Genre: {info.get("Genre") or "Not disclosed"}')
                 print(f'Year of release: {info.get("Year") or "Not disclosed"}')
                 print('`' * 30)
                 follow_up = input('Are you sure:(Y/N) ').strip().capitalize()
                 if follow_up == 'Y':
                     wishlist.pop(book)
                     return f'Book name: {book} has been removed!'
                 return f'Book name: {book} still saved!'
            elif todo == '2':
                print('Congrants in getting the books.!')
                books_read[book] = info
                wishlist.pop(book)
                print('*' * 30)
                print(f'Book name: {book}')
                print(f'Book Author: {info.get("Author") or "Not disclosed"}') 
                print(f'Book Genre: {info.get("Genre") or "Not disclosed"}') 
                print(f'Year of release: {info.get("Year") or "Not disclosed"}')
                print(f'Book {book} added successfully!!!!')                  
                print('`' * 30)
            else:
                return 'Plsease select option 1-2'

    return 'Please select option 1-2
        

def add(books_read, wishlist):
    print('*' * 30)
    print('1.BOOKS I READ ALREADY')
    print('2.WISH LIST')
    print('*' * 30)
    choice = input('Select option (1-2): ').strip()
    if choice == "1":
        print('BOOKS READ!'.center(20))
        book = input('Enter book name: ').strip().capitalize()
        author = input('Enter the book author: ').strip().capitalize()
        genre = input("Enter the book's genre: ").strip().capitalize()
        year = input('Enter the year the book was released: ').strip().capitalize()
        books_read[book] = {'Author' : author, 'Genre' : genre , 'Year' : year}
        print(books_read)
    elif choice == "2":
        print('WISHLIST!'.center(20))
        book = input('Enter book name: ').strip().capitalize()
        author = input("Enter the book author: ").strip().capitalize()
        genre = input("Enter the book's genre: ").strip().capitalize()
        year = input('Enter the year the book was releassed: yyyy ').strip().capitalize()
        wishlist[book] = {'Author' : author , 'Genre' : genre , 'Year' : year}
        
    else:
        print('Invaild choice,select option between (1-2)')


def search(wishlist, books_read):
    print('*' * 30)
    print('1.BOOK READ')
    print('2.WISHLIST')
    print('*' * 30)
    option = input('Please select option 1-2: ').strip()
    if option == "1":
        print('WELCOME TO BOOKS READ'.center(15))
        book = input('Enter book name: ').strip().capitalize()
        if book in books_read:
            info = books_read[book]
            print('*' * 20)
            print(f"Book name: {book}")
            print(f"Author: {info.get('Author') or 'Not Disclosed'}")
            print(f"Genre: {info.get('Genre') or 'Not Disclosed'}")
            print(f"Year: {info.get('Year') or 'Not Disclosed'}")
            print('*' * 20)
        else: 
            print(f'Book name: {book} does not exist')
    elif option == "2":
        print('WELCOME TO WISHLIST'.center(15))
        book = input('Enter book name: ').strip().capitalize()
        if book in wishlist:
            info = wishlist[book]
            print('*' * 20)
            print(f'Book name: {book}')
            print(f"Author: {info.get('Author') or 'Not Disclosed'}")
            print(f"Genre: {info.get('Genre') or 'Not Disclosed'}")
            print(f"Year: {info.get('Year')  or 'Not Disclosed'}")
            print('*' * 20)
        else:
            print(f'Book name: {book} does not exist')
    else:
        print('Invalid option,please select 1-2')


def view(books_read, wishlist):
    print('*' * 20)
    print('1.VIEW BOOKS READ')
    print('2.VIEW WISHLIST')
    print('*' * 20)
    option = input("Select option (1-2): ")
    if option == '1':
        print('*' * 30)
        print('WELCOME TO BOOKS READ'.center(30))
        print('*' * 30)
        if len(books_read) == 0:
            print('Books read empty,check Wishlist or add new book')
        else:
            for book, info in books_read.items():
                print(f'Book name | {book}')
                print(f'Book Author | {info.get('Author')}')
                print(f'Book genre | {info.get('Genre') or 'Not disclosed'}')
                print(f'Book release | {info.get('Year') or 'Not disclose' }')
                
    elif option == '2':
        print('*' * 30)
        print('WELCONE TO THE WISHLIST'.center(30))
        print('*' * 30)
        if len(wishlist) == 0:
            print('Wishlist empty,Add books new books')
        else:
            for book, info in wishlist.items():
                print(f'Book name | {book}')
                print(f'Book autor | {info.get('author') or 'Not disclosed!'}')
                print(f'Book genre | {info.get('genre') or 'Not disclosed!'}')
                print(f'Book release | {info.get('year') or 'Not disclosed!'}')
    else:
        print('Invalid choice,please select option (1-2)')