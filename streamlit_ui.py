# streamlit_app.py

import streamlit as st
from pathlib import Path
import os

st.set_page_config(page_title="CRUD File Manager", layout="centered")

st.title("📂 CRUD File & Folder Manager")

# ------------------ Helper Function ------------------ #

def show_files():
    st.subheader("Files & Folders")
    p = Path('')
    items = list(p.rglob('*'))

    if items:
        for index, file in enumerate(items):
            st.write(f"{index+1} - {file}")
    else:
        st.write("No files or folders found.")


# ------------------ Sidebar Menu ------------------ #

menu = st.sidebar.selectbox(
    "Choose Operation",
    [
        "Create File",
        "Read File",
        "Update File",
        "Delete File",
        "Rename File",
        "Create Folder",
        "Delete Folder"
    ]
)

show_files()

# ------------------ Create File ------------------ #

if menu == "Create File":

    st.header("Create File")

    file_name = st.text_input("Enter file name")
    content = st.text_area("Enter file content")

    if st.button("Create File"):
        p = Path(file_name)

        if p.exists():
            st.error("FILE ALREADY EXISTS")
        else:
            with open(file_name, 'w') as file:
                file.write(content)

            st.success("FILE CREATED SUCCESSFULLY")


# ------------------ Read File ------------------ #

elif menu == "Read File":

    st.header("Read File")

    file_name = st.text_input("Enter file name")

    if st.button("Read File"):
        p = Path(file_name)

        if p.exists():
            with open(file_name, 'r') as file:
                st.text(file.read())
        else:
            st.error("FILE NOT FOUND")


# ------------------ Update File ------------------ #

elif menu == "Update File":

    st.header("Update File")

    file_name = st.text_input("Enter file name")

    option = st.radio(
        "Choose Update Type",
        ["Overwrite", "Append"]
    )

    content = st.text_area("Enter new content")

    if st.button("Update File"):

        p = Path(file_name)

        if p.exists():

            if option == "Overwrite":
                with open(file_name, 'w') as file:
                    file.write(content)

            elif option == "Append":
                with open(file_name, 'a') as file:
                    file.write(content)

            st.success("FILE UPDATED")

        else:
            st.error("FILE NOT FOUND")


# ------------------ Delete File ------------------ #

elif menu == "Delete File":

    st.header("Delete File")

    file_name = st.text_input("Enter file name")

    if st.button("Delete File"):

        p = Path(file_name)

        if p.exists():
            os.remove(p)
            st.success("FILE DELETED")
        else:
            st.error("FILE NOT FOUND")


# ------------------ Rename File ------------------ #

elif menu == "Rename File":

    st.header("Rename File")

    old_name = st.text_input("Enter old file name")
    new_name = st.text_input("Enter new file name")

    if st.button("Rename File"):

        p = Path(old_name)

        if p.exists():
            p.rename(new_name)
            st.success("FILE RENAMED")
        else:
            st.error("FILE NOT FOUND")


# ------------------ Create Folder ------------------ #

elif menu == "Create Folder":

    st.header("Create Folder")

    folder_name = st.text_input("Enter folder name")

    if st.button("Create Folder"):

        p = Path(folder_name)

        if p.exists():
            st.error("FOLDER ALREADY EXISTS")
        else:
            p.mkdir()
            st.success("FOLDER CREATED")


# ------------------ Delete Folder ------------------ #

elif menu == "Delete Folder":

    st.header("Delete Folder")

    folder_name = st.text_input("Enter folder name")

    if st.button("Delete Folder"):

        p = Path(folder_name)

        if p.exists():
            p.rmdir()
            st.success("FOLDER DELETED")
        else:
            st.error("FOLDER NOT FOUND")