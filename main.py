def book_list_view(library):
    if not library:
        print("В библиотеке нет книг")
        return

    print("Книги:")
    for name in library:
        print(name)


def add_book(library, title, author, year):
    if title in library:
        command = input("Книга с таким названием уже есть в библиотеке, обновить о ней информацию?(да/нет) ").lower()
        if command == "нет": return
        if command != "да":
            raise ValueError("Введена неправильная команда")

    library.update({ title: [author, year, None] })


library = {
    "Два Капитана": ["Каверин В.А.", 1944, True],
    "Обитаемый остров": ["Братья Стругацкие", 1969, False]
}

book_list_view(library)
add_book(library, "Два Капитана", "Каверин В.А", 1955)
add_book(library, "Отель 'У погибшего альпиниста'", "Братья Стругацкие", 1970)
book_list_view(library)