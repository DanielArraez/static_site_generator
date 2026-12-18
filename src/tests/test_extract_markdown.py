import unittest
from extract_markdown import extract_markdown_images, extract_markdown_links


class TestExtract_Markdown(unittest.TestCase):
    def test_img(self):
        node1 = extract_markdown_images("This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)")
        node1t = [('image', 'https://i.imgur.com/zjjcJKZ.png')]
        self.assertListEqual(node1, node1t)

        node2 = extract_markdown_images("This is text with an ![image](https://i.imgur.com/zjjcJKZ.png), this is a link [image](https://i.imgur.com/zjjcJKZ.png)")
        node2t = [('image', 'https://i.imgur.com/zjjcJKZ.png')]
        self.assertListEqual(node2, node2t)

        node3 = extract_markdown_images("This is text with an *[image](https://i.imgur.com/zjjcJKZ.png)")
        node3t = []
        self.assertListEqual(node3, node3t)

        node4 = extract_markdown_images("This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) but a test with ![something](https://i.imgur.com/zjjcJKZ.png), !![image](https://i.imgur.com/zjjcJKZ.png)")
        node4t = [('image', 'https://i.imgur.com/zjjcJKZ.png'), ('something', 'https://i.imgur.com/zjjcJKZ.png'), ('image', 'https://i.imgur.com/zjjcJKZ.png')]
        self.assertListEqual(node4, node4t)

    def text_link(self):
        node1 = extract_markdown_links("This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)")
        node1t = []
        self.assertListEqual(node1, node1t)

        node2 = extract_markdown_links("This is text with an [image](https://i.imgur.com/zjjcJKZ.png)")
        node2t = [('image', 'https://i.imgur.com/zjjcJKZ.png')]
        self.assertListEqual(node2, node2t)

        node3 = extract_markdown_links("This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)[image](https://i.imgur.com/zjjcJKZ.png)[image](https://i.imgur.com/zjjcJKZ.png)")
        node3t = [('image', 'https://i.imgur.com/zjjcJKZ.png'), ('image', 'https://i.imgur.com/zjjcJKZ.png')]
        self.assertListEqual(node3, node3t)

        node4 = extract_markdown_links("This is text with an ![image][image](https://i.imgur.com/zjjcJKZ.png)(https://i.imgur.com/zjjcJKZ.png)")
        node4t = [('image', 'https://i.imgur.com/zjjcJKZ.png')]
        self.assertListEqual(node4, node4t)


    if __name__ == "__main__":
        unittest.main()

# text = "This is text with a ![rick roll](https://i.imgur.com/aKaOqIh.gif) and ![obi wan](https://i.imgur.com/fJRm4Vk.jpeg)"
#
# text = "This is text with a link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)"
