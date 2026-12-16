import unittest
from htmlnode import HTMLNode

class TestHTMLNode(unittest.TestCase):
    def test_eq(self):

        node1 = HTMLNode("a", "text inside a paragraph").props_to_html()
        node1t = ""
        self.assertEqual(node1, node1t)

        node2 = HTMLNode("p", props={"html": "www.internet.com", "id": "je234kh45%6l"}).props_to_html()
        node2t = ""
        self.assertNotEqual(node2, node2t)

        node21 = HTMLNode("p", props={"html": "www.internet.com", "id": "je234kh45%6l"}).props_to_html()
        node21t = ' html="www.internet.com" id="je234kh45%6l"'
        self.assertEqual(node21, node21t)

        node3 = HTMLNode().props_to_html()
        node3t = ""
        self.assertEqual(node3, node3t)

        node4 = HTMLNode("div", "The long story never told", node2, {"colour": "red_with_a_bit_of_blue"})
        node4t = ""
        self.assertNotEqual(node4, node4t)

        node5 = HTMLNode(children=HTMLNode(children=HTMLNode(children=HTMLNode(children=HTMLNode(children=node2)))))
        node5t = ""
        self.assertNotEqual(node5, node5t)


    if __name__ == "__main__":
        unittest.main()