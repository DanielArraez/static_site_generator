import unittest
from htmlnode import LeafNode

class TestLeafNode(unittest.TestCase):
    def test_eq(self):
        node1 = LeafNode("p", "Hello, world!")
        node1t = "<p>Hello, world!</p>"
        self.assertEqual(node1.to_html(), node1t)

        node2 = LeafNode("div", "Hello, world!", {"html": "www.internet.com", "id": "je234kh45%6l"})
        node2t = '<div html="www.internet.com" id="je234kh45%6l">Hello, world!</div>'
        self.assertEqual(node2.to_html(), node2t)

        node3 = LeafNode("h1", None)
        node3t = ValueError
        with self.assertRaises(node3t):
            node3.to_html()

        node4 = LeafNode(None, "this is my value")
        node4t = "this is my value"
        self.assertEqual(node4.to_html(), node4t)

    if __name__ == "__main__":
        unittest.main()