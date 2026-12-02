def book_list_view(library):
    if len(library) == 0:
        print("В библиотеке нет книг")
        return

    print("Книги:")
    for name in library:
        print(name)


library = {
    "Два Капитана": ["Каверин В.А.", 1944, True],
    "Обитаемый остров": ["Братья Стругацкие", 1969, False]
}

book_list_view(library)