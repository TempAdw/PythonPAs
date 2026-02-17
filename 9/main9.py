import re

def is_valid_ua_phone(phone):
    #Шаблон виду +380, потім код (2 цифри) і номер (7 цифр)
    pattern = r'^\+380\d{9}$'
    return bool(re.match(pattern, phone))

# Тест
print(is_valid_ua_phone(input()))

