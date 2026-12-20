def markdown_to_blocks(text: str) -> list:
    if isinstance(text, str):
        return [block.strip() for block in text.split("\n\n") if block.strip() != ""]

    else:
        raise ValueError("String argument required")


node5 = """
# this a line



## this is another line




###wowowo, another line!
"""


print(markdown_to_blocks(node5))