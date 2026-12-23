from htmlnode import LeafNode, ParentNode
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
                    return LeafNode("h1", block[2:])
                case "## ":
                    return LeafNode("h2", block[3:])
                case "### ":
                    return LeafNode("h3", block[4:])
                case "#### ":
                    return LeafNode("h4", block[5:])
                case "##### ":
                    return LeafNode("h5", block[6:])
                case "###### ":
                    return LeafNode("h6", block[7:])
        case BlockType.CODE:
            return ParentNode("pre", [LeafNode("code", block[3:-3])])
        case BlockType.QUOTE:
            return LeafNode("blockquote", "".join(line.replace(">", "", count= 1) for line in block.splitlines(keepends=True)))
        case BlockType.UNORDERED_LIST:
            return ParentNode("ul", [LeafNode("li", line[2:]) for line in block.splitlines(keepends=True)])
            # return ParentNode("ul", [LeafNode("li", line.replace("- ", "", count=1)) for line in block.splitlines(keepends=True)])
        case BlockType.ORDERED_LIST:
            return ParentNode("ol", [LeafNode("li", line[3:]) for line in block.splitlines(keepends=True)])



quote = """1. first line
2. second line
3. this is another
4. liiiine"""

quote_un = """- first line
- second line
- this is another
- liiiine"""