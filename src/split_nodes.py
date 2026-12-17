from textnode import TextType, TextNode

def split_nodes_delimiter(
        old_nodes: list[TextNode],
        delimiter: str,
        text_type: TextType
) -> list[TextNode]:
    new_nodes = []

    for node in old_nodes:
        if node.text_type != TextType.PLAIN_TEXT.value:
            new_nodes.append(node)
        else:
            split_node = node.text.split(delimiter)
            if len(split_node)%2 ==0:
                raise Exception("Invalid markdown syntax. Closing delimiter not found")
            for i in range(len(split_node)):
                if split_node[i] == "":
                    pass
                elif i%2 != 0:
                    new_nodes.append(TextNode(split_node[i], text_type))
                else:
                    new_nodes.append(TextNode(split_node[i], TextType.PLAIN_TEXT))

        # new_nodes.append(node_list)
    return new_nodes
