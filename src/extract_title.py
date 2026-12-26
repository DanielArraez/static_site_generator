def extract_title(markdown: str) -> str:
    for line in markdown.splitlines():
        if line.startswith("# "):
            return line[2:]
        else:
            raise Exception("Title could not be found in the text. Either cannot be found or format is incorrect. Please make sure Title line starts with '# à")
