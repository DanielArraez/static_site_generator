import unittest
from markdown_to_blocks import markdown_to_blocks


class TestMarkdown_To_Blocks(unittest.TestCase):
    def test_eq(self):
        node1 = markdown_to_blocks("This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)")
        node1t = ["This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"]
        self.assertListEqual(node1, node1t)

        node2t = ValueError
        with self.assertRaises(node2t):
            markdown_to_blocks(["This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)", ""])

        node3 = markdown_to_blocks("""
# Title
## A subtitle

A couple of lines of text with
**bold** and *italic* words.

- A list item
- Another item

[A link](https://markdown.org/)
""")
        node3t = [
            "# Title\n## A subtitle",
            "A couple of lines of text with\n**bold** and *italic* words.",
            "- A list item\n- Another item",
            "[A link](https://markdown.org/)"
            ]
        self.assertListEqual(node3, node3t)


        node4 = markdown_to_blocks("""
# this a line
## this is another line
###wowowo, another line!
""")
        node4t = ["# this a line\n## this is another line\n###wowowo, another line!"]
        self.assertEqual(node4, node4t)

        node5 = markdown_to_blocks("""
        
        # this a line



        ## this is another line




        ###wowowo, another line!
        """)
        node5t = ["# this a line","## this is another line", "###wowowo, another line!"]
        self.assertEqual(node5, node5t)

    if __name__ == "__main__":
        unittest.main()

# text = "This is text with a ![rick roll](https://i.imgur.com/aKaOqIh.gif) and ![obi wan](https://i.imgur.com/fJRm4Vk.jpeg)"
#
# text = "This is text with a link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)"
