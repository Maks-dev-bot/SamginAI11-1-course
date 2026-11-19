def show_menu():
                print("\n=== ЧИТАТЕЛЬСКИЙ ДНЕВНИК ===")
                print("1 - Добавить книгу")
                print("2 - Показать все книги")
                print("3 - Показать последние 5 прочитанных")
                print("4 - Изменить название по номеру")
                print("5 - Поиск по названию")
                print("6 - Статистика")
                print("0 - Выход")
def add_books():
        book = input().strip()
        books.append(book)
        print(f'Книга (book) успешно добавлена!')
def show_books():
        for i in range(len(books)):
                print(f'(i+1), (books[i])')
def display_books(book_list):
        for book in book_list:
                print(f"Название книг")
        

books = []
while True:
        show_menu()
        choice = input().strip()
        if choice == "0":
                print("Выход из программы. До свидания")
                break
               
        if choice == "1":
                add_books()
                
        if choice == "2":
                show_books()
        if choice == "3":
                display_books(book_list)
                if not books:
                        print("Дневник пустой")
                else:
                        for book in books [-5:]:
                                print(book)
        if choice == "4":
                books = int(input()).strip()
                new_name = input().strip()
                if books.isdigit():
                        books = int(books)
                if choice<= books<= len(books):
                        new_name = input().strip()
                if new_name:
                        books[books-1] = new_name
                        print("Название изменено")
                else:
                        print("Название не может быть пустым")
        else:
                print("книги с таким номером нет")
else: 
        print("введите положительное число")          
        

