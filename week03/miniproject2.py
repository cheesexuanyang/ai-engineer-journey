import json

try:
    with open("todo.json", "r") as file:
        todo = json.load(file)
except FileNotFoundError:
     with open("todo.json", "w") as file:
          todo = {}
          json.dump(todo, file)
     
while True:
    try:
        print("1. Add task\n2. View tasks\n3. Mark task as done\n4. Quit")
        user_input = int(input("What would be your selection: "))
        if user_input == 1:
                input_1 = input("What tasks would you like to add: ")
                todo[input_1] = False
                with open("todo.json", "w") as file:
                    json.dump(todo, file)
        elif user_input == 2:
                with open("todo.json", "r") as file:
                    todo = json.load(file)
                    for task, check in todo.items():
                         if check:
                              print(f"[X] {task}")
                         else:
                            print(f"[ ] {task}")
        elif user_input == 3:
             input_task = input("What tasks would you like to mark as done: ")
             if input_task in todo:
                  todo[input_task] = True
                  with open("todo.json", "w") as file:
                       json.dump(todo, file)
             else:
                print("Task not found")
        elif user_input == 4:
             break
        else:
            print("Please enter 1 - 4")
    except ValueError:
        print("Please enter 1 - 4")