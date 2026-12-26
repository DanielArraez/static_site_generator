import os
import shutil
import pathlib
from generate_page import generate_page


def delete_folder(folder:str) -> None:
    for element in os.listdir(folder):
        element_path = os.path.join(folder, element)
        if os.path.isfile(element_path):
            pathlib.Path.unlink(element_path)
        if os.path.isdir(element_path):
            shutil.rmtree(element_path)

def recursive_copying(from_folder: str, to_folder: str) -> None:
    os.makedirs(from_folder, exist_ok=True)
    os.makedirs(to_folder, exist_ok=True)

    for element in os.listdir(from_folder):
        source_element = os.path.join(from_folder, element)
        destination_element = os.path.join(to_folder, element)

        if os.path.isfile(source_element):
            shutil.copy(source_element, destination_element)
        elif os.path.isdir(source_element):
            recursive_copying(source_element, destination_element)


def copy_funct(from_folder: str, to_folder: str) -> None:
    delete_folder(to_folder)
    recursive_copying(from_folder, to_folder)



copy_funct("static", "public")
generate_page("content/index.md", "template.html", "public/index.html")





