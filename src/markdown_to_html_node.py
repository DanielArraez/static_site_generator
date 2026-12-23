from block_to_block_type import block_to_block_type
from htmlnode import HTMLNode, LeafNode, ParentNode
from markdown_to_blocks import markdown_to_blocks
from block_to_block_type import block_to_block_type
from text_to_children import block_to_HTMLNode
from text_to_textnodes import text_to_textnodes
from textnode import text_node_to_html_node

"""
1. full markdown text needs to be converted in blocks of markdown, hased on "markdown_to_blocks"
    this will give me blocks of text separated with to scapes "\n\n"
2. For each block of text, now i need to identify what are they, based on "block_to_block_types"
    this will give me a new list with just the type.
    - now i should have w list, one with each block , and 1 with each type, both same size
3. each block of text, should be added the html code at the beggining <> </>, based on block type
    - i should have now list of TextNodes, with PLAIN_TEXT type, and some of them CODE_TEXT
4. text to texnode
5.textnode to htmlnode
    - how to use here the leafnode, parent node, and html node?

eventually. all the list of htmlnode needs to be returned with <div></div>    

"""

def markdown_to_html_node(markdown)-> list:
    if isinstance(markdown, str):
        # blocks = markdown_to_blocks(markdown)
        # block_types = [block_to_block_type(block) for block in blocks]
        # textnodes = [text_to_textnodes(block) for block in blocks]
        # # html = [block_to_block_type(block) for block in html]

        return ParentNode("div", children=[block_to_HTMLNode(block) for block in markdown_to_blocks(markdown)])
        for block in markdown_to_blocks(markdown):
            return block_to_HTMLNode(block)



        # return blocks
        # return block_types
        # return textnodes


    else:
        raise ValueError("Input needs to be a string")





md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

- first line
- second line
- this is another
- liiiine
"""

# print(markdown_to_html_node(md))

blocks = markdown_to_blocks(md)
block_types = [block_to_block_type(block) for block in blocks]
textnodes = [text_to_textnodes(block) for block in blocks]
htmlnodes = [text_node_to_html_node(textnode) for textnode in textnodes[0]]
# html = [block_to_block_type(block) for block in html]
print(ParentNode("div", md, htmlnodes))

# print(LeafNode("div", md).to_html())


"""
ParentNode("", [text_node_to_html_node(node) for node in text_to_textnodes(ParentNode("div", [text_to_LeafNode(block) for block in blocks]).to_html())]).to_html()
'<><div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p><ul><li>first line\n</li><li>second line\n</li><li>this is another\n</li><li>liiiine</li></ul></div></>'

"""