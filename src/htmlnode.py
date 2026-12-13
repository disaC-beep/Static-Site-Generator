

class HTMLNode():
    def __init__(self, tag=None, value=None, children=None, props=None):
        self.tag = tag
        self.value = value
        self.children = children 
        self.props = props

    def to_html(self):
        raise NotImplementedError()

    def props_to_html(self):
        if not self.props:
            return ''

        text = ''
        for key,value in self.props.items():
            text += f' {key}="{value}"'

        return text
    
    def __repr(self):
        return f'HTMLNode( {self.tag}, {self.value}, {self.children}, {self.props})'

class LeafNode(HTMLNode):
    def __init__(self, tag, value, props=None):
        super().__init__(tag,value,None,props)

    def to_html(self):
        if self.value is None:
            raise ValueError
        if not self.tag:
            return f'{self.value}'

        return f'<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>'

    def __repr__(self):
        return f'LeafNode({self.tag},{self.value},{self.props})'

class ParentNode(HTMLNode):
    def __init__(self, tag, children, props=None):
        super().__init__(tag,None,children,props)

    def to_html(self):
        if not self.children:
            raise ValueError("children attributes required")
        
        children = ''
        for child in self.children:
            text = child.to_html()
            children += text

        return f'<{self.tag}{self.props if self.props else ''}>{children}</{self.tag}>'





