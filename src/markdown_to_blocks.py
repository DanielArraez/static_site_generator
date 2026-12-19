def markdown_to_blocks(text: str) -> list:
    if isinstance(text, str):
        return [block.strip() for block in text.split("\n\n")]

    else:
        raise ValueError("String argument required")

