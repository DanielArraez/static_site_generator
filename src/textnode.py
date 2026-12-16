from enum import Enum

from htmlnode import LeafNode


class TextType(Enum):
    # text (plain)
    # **Bold text**
    # _Italic text_
    # `Code text`
    # Links, in this format: [anchor text](url)
    # Images, in this format: ![alt text](url)

    PLAIN_TEXT = "plain"
    BOLD_TEXT = "bold"
    ITALIC_TEXT = "italic"
    CODE_TEXT = "code"
    LINK_TEXT = "link"
    IMAGE_TEXT = "image"


class TextNode:
    def __init__(self, text: str, text_type: str, url: str=None):
        self.text = text
        self.text_type = text_type.value
        self.url = url

    def __eq__(self, other: object):
        return self.text == other.text and self.text_type == other.text_type and self.url == other.url

    def __repr__(self):
        return f"TextNode({self.text}, {self.text_type}, {self.url})"

def text_node_to_html_node(text_node: TextNode) -> LeafNode:
    # LeafNode(tag, value, prop)
    match text_node.text_type:
        case TextType.PLAIN_TEXT.value:
            return LeafNode(tag=None, value=text_node.text)
        case TextType.BOLD_TEXT.value:
            return LeafNode(tag="b", value=text_node.text)
        case TextType.ITALIC_TEXT.value:
            return LeafNode(tag="i", value=text_node.text)
        case TextType.CODE_TEXT.value:
            return LeafNode(tag="code", value=text_node.text)
        case TextType.LINK_TEXT.value:
            return LeafNode(tag="a", value=text_node.text, props={"html": text_node.url})
        case TextType.IMAGE_TEXT.value:
            return LeafNode(tag="img", value="", props={"src":text_node.url, "alt":text_node.text})
        case _:
            raise Exception("Text type not found")


