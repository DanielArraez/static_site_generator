from htmlnode import LeafNode, ParentNode, HTMLNode
from text_to_textnodes import text_to_textnodes
from textnode import TextNode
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
            return ParentNode("blockquote", text_to_children("".join(line.replace(">", "", count= 1) for line in block.splitlines(keepends=True))))
        case BlockType.UNORDERED_LIST:
            return ParentNode("ul", [ParentNode("li", text_to_children(line[2:])) for line in block.splitlines(keepends=True)])
            # return ParentNode("ul", [LeafNode("li", line[2:]) for line in block.splitlines(keepends=True)])
            # return ParentNode("ul", [LeafNode("li", line.replace("- ", "", count=1)) for line in block.splitlines(keepends=True)])
        case BlockType.ORDERED_LIST:
            return ParentNode("ol", [ParentNode("li", text_to_children(line[3:])) for line in block.splitlines(keepends=True)])
            # return ParentNode("ol", [LeafNode("li", line[3:]) for line in block.splitlines(keepends=True)])


"""

def text_to_LeafNode(block: str) -> LeafNode:
    match block_to_block_type(block):
        case BlockType.PARAGRAPH:
            return LeafNode("p", block.replace("\n", " "))
        case BlockType.HEADING:
            heading_hash = ("# ", "## ", "### ", "#### ", "##### ", "###### ")
            prefix = [hash for hash in heading_hash if block.startswith(hash)]
            # return ParentNode(f"h{prefix.count("#")}", text_to_children(block[1+{prefix.count("#")}:]))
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


"""


md_test_question = """```
This is text that _should_ remain
the **same** even with inline stuff
```"""

md_test_question_io = """```This is text that _should_ remain
the **same** even with inline stuff```"""



ul_block = """- first line
- second line
- this is another
- liiiine"""

[
    ParentNode("li",
               text_to_children(line[2:]))
                for line
                in ul_block.splitlines(keepends=True)
 ]