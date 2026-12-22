from htmlnode import LeafNode
from textnode import TextNode
from block_to_block_type import block_to_block_type, BlockType


def text_to_LeafNode(block: str) -> LeafNode:
    match block_to_block_type(block):
        case BlockType.PARAGRAPH:
            return LeafNode("p", block.replace("\n", " "))
        case BlockType.HEADING:
            heading_hash = ("# ", "## ", "### ", "#### ", "##### ", "###### ")
            prefix = [hash for hash in heading_hash if block.startswith(hash)]
            match prefix[0]:
                case "# ":
                    return LeafNode("H1", block[2:])
                case "## ":
                    return LeafNode("H2", block[3:])
                case "### ":
                    return LeafNode("H3", block[4:])
                case "#### ":
                    return LeafNode("H4", block[5:])
                case "##### ":
                    return LeafNode("H5", block[6:])
                case "###### ":
                    return LeafNode("H6", block[7:])
        case BlockType.CODE:
            return LeafNode("p", block.replace("\n", " "))
        case BlockType.QUOTE:
            return LeafNode("blockquote", block)
        case BlockType.UNORDERED_LIST:
            return LeafNode("p", block.replace("\n", " "))
        case BlockType.ORDERED_LIST:
            return LeafNode("p", block.replace("\n", " "))
