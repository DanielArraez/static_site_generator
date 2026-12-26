import sys

from public_folder_preparation import copy_funct
from generate_pages_recursive import generate_pages_recursive

basepath = sys.argv[0]

copy_funct("static", "docs")
generate_pages_recursive("content", "template.html", "docs", basepath)


