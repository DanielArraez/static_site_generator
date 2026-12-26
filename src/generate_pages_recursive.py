from generate_page import generate_page
import os
from pathlib import Path

def generate_pages_recursive(dir_path_content: str, template_path: str, dest_dir_path: str, basepath: str) -> None:

    for element in os.listdir(dir_path_content):
        path = os.path.join(dir_path_content, element)
        dest_path = os.path.join(dest_dir_path, element)
        if os.path.isfile(path) and path.endswith(".md"):
            generate_page(path, template_path, Path(dest_path).with_suffix(".html"), basepath)
        elif os.path.isdir(path):
            generate_pages_recursive(path, template_path, dest_path, basepath)

