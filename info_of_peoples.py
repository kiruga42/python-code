import json
import sys

with open("peoples.json") as f:
    d_of_people = json.load(f)


def find_info(d_of_people: dict) -> str:

    name = input("Вітаю\n\nПро кого ви хочете дізнатись інформацію: ")

    if name.title() in d_of_people.keys():
        print(f"Людина з іменем {name.title()} є в списку\n")
        info = input("Введіть інформацію, яку хочете про неї дізнатись(q - вийти)")
    else:
        print("Вибачте такого імені немає в списку")
        return

    if info == "q":
        sys.exit()

    return f"Name: {name.title()}\n\ninfo: {info} -> {d_of_people[name.title()][info]}"


print(find_info(d_of_people))


# IT'S A BETA VERSION
