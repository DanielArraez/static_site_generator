from public_folder_preparation import copy_funct
from generate_page import generate_page
from generate_pages_recursive import generate_pages_recursive




copy_funct("static", "public")
# generate_page("content/index.md", "template.html", "public/index.html")
generate_pages_recursive("content", "template.html")





