import unittest
from split_nodes import split_nodes_images, split_nodes_links
from textnode import TextType, TextNode


class TestSplit_Nodes_image_link(unittest.TestCase):
    def test_image(self):
        node1 = split_nodes_links([
            TextNode(
            "This is text with a link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)",
            TextType.PLAIN_TEXT,
        )]
        )
        node1t = [
            TextNode("This is text with a link ", TextType.PLAIN_TEXT),
            TextNode("to boot dev", TextType.LINK_TEXT, "https://www.boot.dev"),
            TextNode(" and ", TextType.PLAIN_TEXT),
            TextNode(
                "to youtube", TextType.LINK_TEXT, "https://www.youtube.com/@bootdotdev"
            )
        ]
        self.assertEqual(node1, node1t)

        node2 = split_nodes_links([
            TextNode(
            "This is text with a link ![to boot dev](https://www.boot.dev)[to youtube](https://www.youtube.com/@bootdotdev)",
            TextType.PLAIN_TEXT,
        )]
        )
        node2t = [
            TextNode("This is text with a link ![to boot dev](https://www.boot.dev)", TextType.PLAIN_TEXT),
            TextNode(
                "to youtube", TextType.LINK_TEXT, "https://www.youtube.com/@bootdotdev"
            )
        ]
        self.assertEqual(node2, node2t)

        node3 = split_nodes_links([
            TextNode(
            "This is text with a link [to boot dev](https://www.boot.dev)[to youtube][to youtube](https://www.youtube.com/@bootdotdev)(https://www.youtube.com/@bootdotdev)",
            TextType.PLAIN_TEXT,
        )]
        )
        node3t = [
            TextNode("This is text with a link ", TextType.PLAIN_TEXT),
            TextNode("to boot dev", TextType.LINK_TEXT, "https://www.boot.dev"),
            TextNode("[to youtube]", TextType.PLAIN_TEXT),
            TextNode(
                "to youtube", TextType.LINK_TEXT, "https://www.youtube.com/@bootdotdev"
            ),
            TextNode("(https://www.youtube.com/@bootdotdev)", TextType.PLAIN_TEXT)
        ]
        self.assertEqual(node3, node3t)



    def test_eq_link(self):
        node1 = split_nodes_images([
            TextNode(
            "This is text with a link ![to boot dev](https://www.boot.dev) and ![to youtube](https://www.youtube.com/@bootdotdev)",
            TextType.PLAIN_TEXT,
        )]
        )
        node1t = [
            TextNode("This is text with a link ", TextType.PLAIN_TEXT),
            TextNode("to boot dev", TextType.IMAGE_TEXT, "https://www.boot.dev"),
            TextNode(" and ", TextType.PLAIN_TEXT),
            TextNode(
                "to youtube", TextType.IMAGE_TEXT, "https://www.youtube.com/@bootdotdev"
            )
        ]
        self.assertEqual(node1, node1t)

        node2 = split_nodes_images([
            TextNode(
            "This is text with a link [to boot dev](https://www.boot.dev)![to youtube](https://www.youtube.com/@bootdotdev)",
            TextType.PLAIN_TEXT,
        )]
        )
        node2t = [
            TextNode("This is text with a link [to boot dev](https://www.boot.dev)", TextType.PLAIN_TEXT),
            TextNode(
                "to youtube", TextType.IMAGE_TEXT, "https://www.youtube.com/@bootdotdev"
            )
        ]
        self.assertEqual(node2, node2t)

        node3 = split_nodes_images([
            TextNode(
            "This is text with a link ![to boot dev](https://www.boot.dev)![to youtube]![to youtube](https://www.youtube.com/@bootdotdev)(https://www.youtube.com/@bootdotdev)",
            TextType.PLAIN_TEXT,
        )]
        )
        node3t = [
            TextNode("This is text with a link ", TextType.PLAIN_TEXT),
            TextNode("to boot dev", TextType.IMAGE_TEXT, "https://www.boot.dev"),
            TextNode("![to youtube]", TextType.PLAIN_TEXT),
            TextNode(
                "to youtube", TextType.IMAGE_TEXT, "https://www.youtube.com/@bootdotdev"
            ),
            TextNode("(https://www.youtube.com/@bootdotdev)", TextType.PLAIN_TEXT)
        ]
        self.assertEqual(node3, node3t)


    if __name__ == "__main__":
        unittest.main()