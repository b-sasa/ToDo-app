import json  #ebben a fájl-típusban szeretném majd elmenteni az információkat
import os    #a programnak hozzáférést kell adni a különböző fájlokhoz vezető útvonalakhoz
from datetime import datetime
from todo import ToDo 
from enums import Category, Priority #az enumerate-ek importálása

#print("To DO App")
#todo = ToDo(
    #id=1,
   # title="Tanulás",
    #description= "Python gyakorlás",
    #category = Category.STUDY,
    #due_date=datetime(2026, 5, 21),
    #priority=Priority.HIGH
#)

#print(todo)
#todo.start()
#print(todo.is_overdue())
#todo.mark_done()
#print("------------")
#print(todo)

todos = []
next_id = 1
name = input("Hogy hívnak?")
file = name+"_todos.json"

# adatok betöltése
def load_todos():
    global todos, next_id

    if not os.path.exists(file):
        return

    with open(file, "r", encoding="utf-8") as f:
        data = json.load(f)
        todos = [ToDo.from_dict(item) for item in data] # az elemből objektum lesz

    if todos:
        next_id = max(t.id for t in todos) + 1


# adatok mentése
def save_todos():
    with open(file, "w", encoding="utf-8") as f:
        json.dump([t.to_dict() for t in todos], f, indent=4, ensure_ascii=False)

def choose_category():
    print("Válassz kategóriát:")
    for i, c in enumerate(Category, start=1):
        print(f"{i}. {c.value}")
    choice = int(input(">> "))
    return list(Category)[choice - 1]


def choose_priority():
    print("Válassz prioritást:")
    for i, p in enumerate(Priority, start=1):
        print(f"{i}. {p.value}")
    choice = int(input(">> "))
    return list(Priority)[choice - 1]


def create_todo():
    global next_id

    title = input("Cím: ")
    description = input("Leírás: ")

    category = choose_category()
    priority = choose_priority()

    due_input = input("Határidő (YYYY-MM-DD): ")
    due_date = datetime.strptime(due_input, "%Y-%m-%d")

    todo = todo.ToDo(
        id=next_id,
        title=title,
        description=description,
        category=category,
        due_date=due_date,
        priority=priority
    )

    todos.append(todo)
    next_id += 1

    print("ToDo létrehozva!\n")


def list_todos():
    if not todos:
        print("Nincs még ToDo.\n")
        return

    for t in todos:
        print(f"[{t.id}] {t.title} | {t.status.value} | {t.priority.value} | {t.due_date.date()}")
    print()


def main_menu():
    load_todos()

    while True:
        print("==== TO DO APP ====")
        print(f"{name} ToDo listája:")
        print("1. Új ToDo létrehozása")
        print("2. ToDo-k listázása")
        print("0. Kilépés")

        choice = input(">> ")

        if choice == "1":
            create_todo()
        elif choice == "2":
            list_todos()
        elif choice == "0":
            save_todos()
            print("Mentve, kilépés...")
            break
        else:
            print("Hibás választás\n")


if __name__ == "__main__":
     main_menu()        