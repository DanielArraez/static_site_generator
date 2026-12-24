import unittest
from textnode import TextNode, TextType, text_node_to_html_node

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

    def test_text(self):
        node = TextNode("This is a text node", TextType.PLAIN_TEXT)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")

        nodett1 = TextNode("This is a text node", TextType.BOLD_TEXT)
        html_nodett1 = text_node_to_html_node(nodett1)
        self.assertEqual(html_nodett1.tag, "b")
        self.assertEqual(html_nodett1.value, "This is a text node")

        nodett2 = TextNode("This is a text node", TextType.ITALIC_TEXT)
        html_nodett2 = text_node_to_html_node(nodett2)
        self.assertEqual(html_nodett2.tag, "i")
        self.assertEqual(html_nodett2.value, "This is a text node")

        nodett3 = TextNode("This is a text node", TextType.CODE_TEXT)
        html_nodett3 = text_node_to_html_node(nodett3)
        self.assertEqual(html_nodett3.tag, "code")
        self.assertEqual(html_nodett3.value, "This is a text node")

        nodett4 = TextNode("This is a text node", TextType.LINK_TEXT, "www.text.net")
        html_nodett4 = text_node_to_html_node(nodett4)
        self.assertEqual(html_nodett4.tag, "a")
        self.assertEqual(html_nodett4.value, "This is a text node")
        self.assertEqual(html_nodett4.props, {"href": "www.text.net"})

        nodett5 = TextNode("This is a text node", TextType.IMAGE_TEXT, "www.image.com")
        html_nodett5 = text_node_to_html_node(nodett5)
        self.assertEqual(html_nodett5.tag, "img")
        self.assertEqual(html_nodett5.value, "")
        self.assertEqual(html_nodett5.props, {"src":"www.image.com", "alt":"This is a text node"})

    if __name__ == "__main__":
        unittest.main()