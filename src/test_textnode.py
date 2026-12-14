import unittest
from textnode import TextNode, TextType

class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a test Node", TextType.BOLD_TEXT)
        node2 = TextNode("This is a test Node", TextType.BOLD_TEXT)
        self.assertEqual(node, node2)

        node11 = TextNode("This is a test Node", TextType.ITALIC_TEXT)
        node12 = TextNode("This is a test Node", TextType.BOLD_TEXT)
        self.assertNotEqual(node11, node12)

        node21 = TextNode("This is a test Node", TextType.LINK_TEXT, "www.sam.com")
        node22 = TextNode("This is a test Node", TextType.BOLD_TEXT)
        self.assertNotEqual(node21, node22)

        node31 = TextNode("This is a text Node", TextType.ITALIC_TEXT)
        node32 = TextNode("This is a test Node", TextType.ITALIC_TEXT)
        self.assertNotEqual(node31, node32)

        node41 = TextNode("This is a test Node", TextType.ITALIC_TEXT, "www.sam.com")
        node42 = TextNode("This is a test Node", TextType.BOLD_TEXT, "www.sam.com")
        self.assertNotEqual(node41, node42)

        node51 = TextNode("This is a test Node", TextType.LINK_TEXT, "www.sam.com")
        node52 = TextNode("This is a test Node", TextType.LINK_TEXT, "www.sam.com")
        self.assertEqual(node51, node52)

    if __name__ == "__main__":
        unittest.main()