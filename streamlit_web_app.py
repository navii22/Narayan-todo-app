import streamlit as st
import functions
todos = functions.get_todos_read()

def append_todo():
    todo = st.session_state["newly_todos"] + "\n"
    todos.append(todo)
    functions.write_todos(todos)

st.title("Hari narayan todo web app!")
st.subheader("Streamlit web apps are the best")
st.subheader("mastering python is the key only!")
st.write("Start adding your todos")

for index, todo in enumerate(todos):
    checkbox = st.checkbox(todo)
    if checkbox:
        todos.pop(index)
        functions.write_todos(todos)
        st.rerun()

st.text_input(label="Enter below", placeholder="Enter your new todo...",
              on_change=append_todo, key="newly_todos")