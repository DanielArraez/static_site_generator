from markdown_to_html_node import markdown_to_html_node
import unittest


class markdown_to_html_code(unittest.TestCase):
    def test_heading(self):
        md = """
    ## A **bold** heading

    # Another one
    """

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><h2>A <b>bold</b> heading</h2><h1>Another one</h1></div>",
        )

    def test_unordered_list(self):
        md = """
- first
- second with _italic_
- third with `code`
    """

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ul><li>first</li><li>second with <i>italic</i></li><li>third with <code>code</code></li></ul></div>",
        )

    def test_ordered_list(self):
        md = """
1. first
2. second with **bold**
"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ol><li>first</li><li>second with <b>bold</b></li></ol></div>",
        )

    def test_mixed_document(self):
        md = """
# Title with `code`

Intro paragraph with **bold**
on two lines

- item _one_
- item **two**

1. step one
2. step two
    """

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><h1>Title with <code>code</code></h1>"
            "<p>Intro paragraph with <b>bold</b> on two lines</p>"
            "<ul><li>item <i>one</i></li><li>item <b>two</b></li></ul>"
            "<ol><li>step one</li><li>step two</li></ol></div>",
        )

    def test_code_between_paragraphs(self):
        md = """
Before the code

```
def f():
    return "**not bold**"

def a():
    return "another line"
```

After the code with _italic_
"""


        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>Before the code</p>"
            "<pre><code>\ndef f():\n    return \"**not bold**\"\n\ndef a():\n    return \"another line\"\n</code></pre>"
            "<p>After the code with <i>italic</i></p></div>",
        )

    def test_links_and_images(self):
        md = """
A [link](https://boot.dev) and an ![img](https://x.com/a.png) in a paragraph

- list with [a link](https://boot.dev)
    """

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            '<div><p>A <a href="https://boot.dev">link</a> and an '
            '<img src="https://x.com/a.png" alt="img"></img> in a paragraph</p>'
            '<ul><li>list with <a href="https://boot.dev">a link</a></li></ul></div>',
        )

    def test_heading_levels(self):
        md = """
### Level three

###### Level six with _italic_

####### Seven hashes is not a heading
    """

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><h3>Level three</h3>"
            "<h6>Level six with <i>italic</i></h6>"
            "<p>####### Seven hashes is not a heading</p></div>",
        )

    def test_single_line_quote(self):
        md = """
> a quote with **bold** and a [link](https://boot.dev)
    """

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            '<div><blockquote>a quote with <b>bold</b> and a '
            '<a href="https://boot.dev">link</a></blockquote></div>',
        )


if __name__ == "__main__":
    unittest.main()
