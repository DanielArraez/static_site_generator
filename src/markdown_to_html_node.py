from block_to_block_type import block_to_block_type
from markdown_to_blocks import markdown_to_blocks
from block_to_block_type import block_to_block_type
from text_to_textnodes import text_to_textnodes


def markdown_to_html_node(markdown)-> list:
    if isinstance(markdown, str):
        blocks = markdown_to_blocks(markdown)
        block_types = [block_to_block_type(block) for block in blocks]
        textnodes = [text_to_textnodes(block) for block in blocks]
        # html = [block_to_block_type(block) for block in html]



        # return blocks
        # return block_types
        return textnodes


    else:
        raise ValueError("Input needs to be a string")





md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""

print(markdown_to_html_node(md))