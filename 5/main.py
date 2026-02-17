word = input()#Отримуємо вхідне слово 
with open("in.txt", 'r', encoding="utf-8") as f:#Відкриваємо вхідний файл
    words = f.read().split()#розділяємо текст на слова
    with open("out.txt", 'w', encoding="utf-8") as f2:#Відкриваємо вихідний файл
        if word in words:#Перевіряємо чи слово є в тексті
            f2.write("Слово є")
        else:
            f2.write("Слова немає")
