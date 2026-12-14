print("hello world")
from textnode import TextNode, TextType

def main():
    print(TextNode("This is a funny text", TextType.BOLD_TEXT))
    print(TextNode("Some website link", TextType.LINK_TEXT, "https://www.boot.dev"))


main()