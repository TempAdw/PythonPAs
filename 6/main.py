import json
#Відкриваємо файл
with open("in.json", "r", encoding="utf-8") as file:
    data = json.load(file)
#Отримуємо ввід, знаходим учня та видаляємо
name = input()
for i in range(len(data["students"])):
    if data["students"][i]["first_name"] == name:
        data["students"].pop(i)
        break
#Записуємо вивід
with open('out.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=1)
