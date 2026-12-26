import sys

from public_folder_preparation import copy_funct
from generate_pages_recursive import generate_pages_recursive


if len(sys.argv) > 0:
    basepath = "/"
else:
    basepath = sys.argv[1]

copy_funct("static", "docs")
generate_pages_recursive("content", "template.html", "docs", basepath)


