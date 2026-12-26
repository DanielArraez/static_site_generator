from extract_title import extract_title
from markdown_to_html_node import markdown_to_html_node
import os

def generate_page(from_path: str, template_path: str, dest_path: str, basepath: str) -> None:
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")

    with open(from_path, "r") as m:
        markdown_from_path = m.read()

    with open(template_path, "r") as t:
        template_template_path = t.read()

    markdown_title = extract_title(markdown_from_path)
    markdown_converted_to_html = markdown_to_html_node(markdown_from_path).to_html()

    html_replaced = template_template_path.replace("{{ Title }}", markdown_title)
    html_replaced = html_replaced.replace("{{ Content }}", markdown_converted_to_html)
    html_replaced = html_replaced.replace('href="/',  f'href="{basepath}')
    html_replaced = html_replaced.replace('src="/',  f'src="{basepath}')

    os.makedirs(os.path.dirname(dest_path), exist_ok=True)

    with open(dest_path, "w") as i:
        i.write(html_replaced)