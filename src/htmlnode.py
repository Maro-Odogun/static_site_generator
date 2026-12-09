class HTMLNode:
    def __init__(self, tag: str | None = None, value: str | None = None, children = None, props: dict[str, str] | None = None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError()

    def props_to_html(self):
        html_string = ""

        if self.props is None:
            return html_string

        for prop in self.props:
            html_string += f" {prop}=\"{self.props[prop]}\""

        return html_string.strip()

    def __repr__(self):
        return f"{self.tag} - {self.value} - {self.children} - {self.props}"


class LeafNode(HTMLNode):
    def __init__(self, tag: str | None, value: str | None, props: dict[str, str] | None = None):
        super().__init__(tag=tag, value=value, children=None, props=props)

    def to_html(self):
        if self.value is None:
            raise ValueError("All leaf nodes must have a value")

        if self.tag is None:
            return self.value

        if self.props is not None:
            html_string = self.props_to_html()
            return f"<{self.tag} {html_string}>{self.value}</{self.tag}>"
        else:
            return f"<{self.tag}>{self.value}</{self.tag}>"

    def __repr__(self):
        return f"{self.tag} - {self.value} - {self.props}"


class ParentNode(HTMLNode):
    def __init__(self, tag: str | None, children = None, props: dict[str, str] | None = None):
        super().__init__(tag=tag, children=children, value=None, props=props)

    def to_html(self):
        if self.tag is None:
            raise ValueError("Missing tags")

        if self.children is None:
            raise ValueError("Must have children")

        final_string = ""
        for child in self.children:
            final_string += child.to_html()

        return f"<{self.tag}>{final_string}</{self.tag}>"

        
