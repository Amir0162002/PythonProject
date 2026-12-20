users = {
    "Алексей": {
        "age": 25,
        "messages": 120,
        "level": 3
    },
    "Иван": {
        "age": 30,
        "messages": 85,
        "level": 2
    }
}
while True:
    print("\n=== МЕНЕДЖЕР ПОЛЬЗОВАТЕЛЕЙ ===")
    print("1. Добавить пользователя")
    print("2. Показать всех пользователей")
    print("3. Найти пользователя")
    print("4. Изменить данные пользователя")
    print("5. Удалить пользователя")
    print("6. Выход")
    choice = input("Выбери действие: ")
    if choice == "1":
        name = input("Введите имя пользователя")
        if name in users:
            print("Пользователь уже есть, не шали")
        else:
            print("Да. добавить пользователя")
            print("Нет. не стоит")
            a = input("выберите действие:")
            if a.lower() == "да":
                b = int(input("Введите возраст"))
                users[name] = {
                    "age": b,
                    "messages": 0,
                    "level": 1
                }
                print("Пользователь добавлен")
            else:
                print("Регистрация отменена")
    elif choice == "2":
        for name, data in users.items():
            print(name, data)
    elif choice == "3":
        name_3 = input("введите имя пользователя")
        if name_3 in users:
            print(users[name_3])
        else:
            print("Пользователь не найдет")
    elif choice == "4":
        name_4 = input("введите имя пользователя")
        if name_4 in users:
            name_4 = input("Введите имя пользователя: ")
            if name_4 in users:
                print("1. Изменить имя")
                print("2. Изменить возраст")
                a = input("Выберите вариант: ")
                if a == "1":
                    new_name = input("Введите новое имя: ")
                    if new_name in users:
                        print("Пользователь с таким именем уже существует")
                    else:
                        data = users.pop(name_4)
                        users[new_name] = data
                        print("Имя успешно изменено")
                elif a == "2":
                    new_age = int(input("Введите новый возраст: "))
                    users[name_4]["age"] = new_age
                    print("Возраст успешно изменён")
                else:
                    print("Такого варианта нет")
            else:
                print("Пользователь не найден")

    elif choice == "5":
        name_5 = input("Введите имя пользователя")
        if name_5 in users:
            users.pop(name_5)
            print("Пользователь удален")
        else:
            print("Пользователь не найден")
    elif choice == "6":
        print("Программа завершена")
        break
    else:
        print("Такого пункта меню нет")