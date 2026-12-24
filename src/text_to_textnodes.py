from split_nodes import split_nodes_images, split_nodes_delimiter, split_nodes_links
from textnode import TextNode, TextType

delimiter_list = {TextType.CODE_TEXT: "`",
                  TextType.BOLD_TEXT: "**",
                  TextType.ITALIC_TEXT: "_"}

split_functions = [split_nodes_links, split_nodes_images]


def text_to_textnodes(text: str) -> list:

    if isinstance(text, str):
        original_node = TextNode(text, TextType.PLAIN_TEXT)
        text_nodes = [original_node]
        for key in delimiter_list:
            text_nodes =  split_nodes_delimiter(text_nodes, delimiter_list[key], key)

        for function in split_functions:
            text_nodes = function(text_nodes)

        return text_nodes


    else:
        raise ValueError("Input needs to be a string")
