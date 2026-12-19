import json
import sys


def found_people_by_name(d_of_people):
    found = False
    print("Вітаю")
    while not found:
        name = input("\nПро кого ви хочете дізнатись інформацію: ").strip().title()
        if name in d_of_people:
            found = True
        elif name == "":
            pass
        else:
            print("Такого імені нема")
    return name


def get_menu(items):
    return input(
        f"Введіть інформацію, яку хочете про неї дізнатись(q - вийти)\n\n{' \n'.join(items)}\n\n-> "
    )


def select_item(name, items):
    found = False
    while not found:
        info = get_menu(items).lower().strip()
        if info not in d_of_people[name]:
            print(f"Вибачте, ключа '{info}' немає для {name}")
        else:
            found = True
        if info == "q":
            sys.exit()

    return f"\nName: {name.title()}\ninfo: {info} -> {d_of_people[name][info]}"


def find_info(d_of_people: dict) -> str:
    name = found_people_by_name(d_of_people)
    print(f"Людина з іменем {name} є в списку\n")
    prop = d_of_people[name]

    l_of_keys = list(prop.keys())
    info = select_item(name, items=l_of_keys)
    return info


def get_data(filepath: str = "people.json"):
    with open(filepath) as f:
        d_of_people = json.load(f)
        return d_of_people


if __name__ == "__main__":
    d_of_people = get_data()
    # print(d_of_people)
    print(find_info(d_of_people))
