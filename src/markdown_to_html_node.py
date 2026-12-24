from htmlnode import HTMLNode, LeafNode, ParentNode
from markdown_to_blocks import markdown_to_blocks
from text_to_children import block_to_HTMLNode

def markdown_to_html_node(markdown)-> list:
    if isinstance(markdown, str):
        return ParentNode("div", children=[block_to_HTMLNode(block) for block in markdown_to_blocks(markdown)])
    else:
        raise ValueError("Input needs to be a string")

#
# md = """
# # A heading
#
# A paragraph with **bold**
# across two lines
#
# > a quote line
# > second quote line
#
# - item one
# - item with _italic_
#
# 1. first
# 2. second with `code`
#
# ```
# raw _text_ with **stars**
# second line
# ```
# """
#
# node = markdown_to_html_node(md)
# print(node.to_html())

