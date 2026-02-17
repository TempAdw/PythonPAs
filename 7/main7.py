#Ввід користувача
name = input()
#Відкриваємо файл
try:
    with open(f'{name}.txt','r',encoding='utf-8')  as f:
        print(f.read())
#Якщо файлу не існує - повідомляємо
except:
    print("файлу не існує")
