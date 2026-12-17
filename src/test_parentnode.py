import unittest
from htmlnode import ParentNode, LeafNode

class TestParentNode(unittest.TestCase):
    def test_eq(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )

        node1 = ParentNode(None, None)
        node1t = ValueError
        with self.assertRaises(node1t):
            node1.to_html()

        node2 = ParentNode("a", None)
        node2t = ValueError
        with self.assertRaises(node2t):
            node2.to_html()

        node3 = ParentNode(None, "b")
        node3t = ValueError
        with self.assertRaises(node3t):
            node3.to_html()

        node4 = ParentNode("a", "b")
        node4t = ValueError
        self.assertNotEqual(node4, node4t)



    if __name__ == "__main__":
        unittest.main()