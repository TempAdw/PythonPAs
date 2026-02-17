class library:
    def __init__(self, books):
        self.__books = books

    def addBook(self, value):
        self.__books.append(value)

    def deleteBook(self, value):
        self.__books.remove(value)

    def checkBooks(self):
        print(self.__books)
#Створюємо бібліотеку та перевіряємо значення
lib = library(['1984','Brave New World','Animal Farm'])
lib.checkBooks()
#Додаємо книгу та перевіряємо значення
lib.addBook('Анегдоти')
lib.checkBooks()
#Видаляємо книгу та перевіряємо значення
lib.deleteBook('1984')
lib.checkBooks()
