import unittest
from split_nodes_delimiter import split_nodes_delimiter
from textnode import TextType, TextNode


class TestSplit_Nodes_Delimiter(unittest.TestCase):
    def test_eq(self):

        node1 = split_nodes_delimiter([
            TextNode("this is a text in _italic_ format with _underscores_ simbols", TextType.PLAIN_TEXT)
            ],
            "_", TextType.ITALIC_TEXT)
        node1t = [
            TextNode("this is a text in ", TextType.PLAIN_TEXT),
            TextNode("italic", TextType.ITALIC_TEXT),
            TextNode(" format with ", TextType.PLAIN_TEXT),
            TextNode("underscores", TextType.ITALIC_TEXT),
            TextNode(" simbols", TextType.PLAIN_TEXT)
        ]
        self.assertEqual(node1, node1t)

        node2 = split_nodes_delimiter([
            TextNode("**this** is a text in **bold** format with _underscores_ simbols and **starts**", TextType.PLAIN_TEXT),
            TextNode("text inside a paragraph", TextType.PLAIN_TEXT)
            ],
            "**", TextType.BOLD_TEXT)
        node2t = [
            TextNode("this", TextType.BOLD_TEXT),
            TextNode(" is a text in ", TextType.PLAIN_TEXT),
            TextNode("bold", TextType.BOLD_TEXT),
            TextNode(" format with _underscores_ simbols and ", TextType.PLAIN_TEXT),
            TextNode("starts", TextType.BOLD_TEXT),
            TextNode("text inside a paragraph", TextType.PLAIN_TEXT)
        ]
        self.assertEqual(node2, node2t)

        with self.assertRaises(Exception):
            split_nodes_delimiter([
                TextNode("this `code` format should be `ìncorrect", TextType.PLAIN_TEXT),
                TextNode("text inside a paragraph", TextType.PLAIN_TEXT)
            ],
                "`", TextType.CODE_TEXT)

        node4 = split_nodes_delimiter([
            TextNode("this `code` format should be `correct`", TextType.PLAIN_TEXT),
            TextNode("but double _text_ here", TextType.PLAIN_TEXT)
            ],
            "`", TextType.CODE_TEXT)
        node4t = [
            TextNode("this ", TextType.PLAIN_TEXT),
            TextNode("code", TextType.CODE_TEXT),
            TextNode(" format should be ", TextType.PLAIN_TEXT),
            TextNode("correct", TextType.CODE_TEXT),
            TextNode("but double _text_ here", TextType.PLAIN_TEXT)
        ]
        self.assertEqual(node4, node4t)

        node5 = split_nodes_delimiter(node1+node2+node4, "_", TextType.ITALIC_TEXT )
        node5t = [
            TextNode("this is a text in ", TextType.PLAIN_TEXT),
            TextNode("italic", TextType.ITALIC_TEXT),
            TextNode(" format with ", TextType.PLAIN_TEXT),
            TextNode("underscores", TextType.ITALIC_TEXT),
            TextNode(" simbols", TextType.PLAIN_TEXT),

            TextNode("this", TextType.BOLD_TEXT),
            TextNode(" is a text in ", TextType.PLAIN_TEXT),
            TextNode("bold", TextType.BOLD_TEXT),
            TextNode(" format with ", TextType.PLAIN_TEXT),
            TextNode("underscores", TextType.ITALIC_TEXT),
            TextNode(" simbols and ", TextType.PLAIN_TEXT),

            TextNode("starts", TextType.BOLD_TEXT),
            TextNode("text inside a paragraph", TextType.PLAIN_TEXT),

            TextNode("this ", TextType.PLAIN_TEXT),
            TextNode("code", TextType.CODE_TEXT),
            TextNode(" format should be ", TextType.PLAIN_TEXT),
            TextNode("correct", TextType.CODE_TEXT),
            TextNode("but double ", TextType.PLAIN_TEXT),
            TextNode("text", TextType.ITALIC_TEXT),
            TextNode(" here", TextType.PLAIN_TEXT)

        ]
        self.assertEqual(node5, node5t)


    if __name__ == "__main__":
        unittest.main()