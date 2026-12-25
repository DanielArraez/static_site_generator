from htmlnode import HTMLNode, LeafNode, ParentNode
from markdown_to_blocks import markdown_to_blocks
from text_to_children import block_to_HTMLNode

def markdown_to_html_node(markdown)-> list:
    if isinstance(markdown, str):
        return ParentNode("div", children=[block_to_HTMLNode(block) for block in markdown_to_blocks(markdown)])
    else:
        raise ValueError("Input needs to be a string")
