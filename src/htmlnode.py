class HTMLNode():
    def __init__(self,
                 tag: str | None = None,
                 value: str | None = None,
                 children: list[object] | None = None,
                 props: dict | None = None
                 ):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError

    def props_to_html(self):
        formatted_result = ""
        if self.props is not None:
            for prop in self.props:
                formatted_result += f' {prop}="{self.props[prop]}"'

        return formatted_result

    def __repr__(self):
        return f"""
            tag: {self.tag}
            value: {self.value}
            children: {self.children}
            props: {self.props}
        """

class LeafNode(HTMLNode):
    def __init__(self, tag: str | None, value: str, props: dict | None = None):
        super().__init__(tag, value,  props=props)

    def to_html(self):
        if self.value is None:
            raise ValueError("Value missing")
        if self.tag is None:
            return f"{self.value}"
        else:
            return f"<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>"

    def __repr__(self):
        return f"""
            tag: {self.tag}
            value: {self.value}
            props: {self.props}
        """

class ParentNode(HTMLNode):
    def __init__(self, tag: str, children:list[object], props:dict | None = None):
        super().__init__(tag, children=children, props=props)

    def to_html(self):
        if self.tag is None:
            raise ValueError("Tag missing")
        if self.children is None:
            raise ValueError("Children missing")
        else:
            return f'<{self.tag}>{"".join([child.to_html() for child in self.children])}</{self.tag}>'
