def markdown_to_blocks(text: str) -> list:
    if isinstance(text, str):
        return [block.strip() for block in text.split("\n\n") if block.strip() != ""]

    else:
        raise ValueError("Input needs to be a string")