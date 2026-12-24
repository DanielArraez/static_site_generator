from htmlnode import LeafNode, ParentNode, HTMLNode
from text_to_textnodes import text_to_textnodes
from block_to_block_type import block_to_block_type, BlockType
from textnode import text_node_to_html_node


def text_to_children(block: str) -> list:
    return [text_node_to_html_node(node) for node in text_to_textnodes(block)]

def block_to_HTMLNode(block: str) -> HTMLNode:
    match block_to_block_type(block):
        case BlockType.PARAGRAPH:
            return ParentNode("p", text_to_children(block.replace("\n", " ")))
        case BlockType.HEADING:
            heading_level = len(block) - len(block.lstrip("#"))
            return ParentNode(f"h{heading_level}", text_to_children(block[1+heading_level:]))
        case BlockType.CODE:
            return ParentNode("pre", [LeafNode("code", block[3:-3])]) # do something with code. see discussion with bootdev chat
        case BlockType.QUOTE:
            return ParentNode("blockquote", text_to_children("".join(line.replace(">", "", count= 1).lstrip(" ").replace("\n","") for line in block.splitlines(keepends=True))))
        case BlockType.UNORDERED_LIST:
            return ParentNode("ul", [ParentNode("li", text_to_children(line[2:])) for line in block.splitlines(keepends=False)])
        case BlockType.ORDERED_LIST:
            return ParentNode("ol", [ParentNode("li", text_to_children(line[3:])) for line in block.splitlines(keepends=False)])
