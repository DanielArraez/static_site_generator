from generate_page import generate_page
import os

def generate_pages_recursive(dir_path_content: str, template_path: str) -> None:

    for element in os.listdir(dir_path_content):
        print(element)
        path = os.path.join(dir_path_content, element)
        if os.path.isfile(path) and path.endswith(".md"):
            generate_page(path, template_path, os.path.join("public", os.path.dirname(path.split("/", maxsplit=1)[1]), "index.html"))
        elif os.path.isdir(path):
            generate_pages_recursive(path, template_path)
