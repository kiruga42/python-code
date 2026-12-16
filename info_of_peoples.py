import json
import sys


def find_info(d_of_people: dict) -> str:

    name = input("Вітаю\n\nПро кого ви хочете дізнатись інформацію: ").strip().title()

    if name.title() in d_of_people.keys():
        print(f"Людина з іменем {name.title()} є в списку\n")
        info = input(
            f"Введіть інформацію, яку хочете про неї дізнатись(q - вийти)\n\n{'\n'.join(f'- {key}' for key in d_of_people[name].keys())}\n\n -> "
        )
    else:
        print("Вибачте такого імені немає в списку")
        return

    if info == "q":
        sys.exit()

    if info not in d_of_people[name]:
        return f"Вибачте, ключа '{info}' немає для {name}."

    return f"Name: {name.title()}\n\ninfo: {info} -> {d_of_people[name.title()][info]}"


with open("peoples.json") as f:
    d_of_people = json.load(f)

    print(find_info(d_of_people))
