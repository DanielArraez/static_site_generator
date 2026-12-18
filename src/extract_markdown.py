import re

def extract_markdown_images(text:str) -> list[tuple, tuple]:
    return re.findall( r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", text)

def extract_markdown_links(text:str) -> list [tuple, tuple]:
    return re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
