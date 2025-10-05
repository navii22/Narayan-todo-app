
def get_todos_read(filepath = "namo.txt"):
  with open(filepath, "r") as file:
    todos = file.readlines()
    return todos

def write_todos(todos, filepath="namo.txt"):
  with open(filepath, "w") as file:
    file.writelines(todos)








