from enum import Enum
from .htmlnode import LeafNode

class TextType(Enum):
    TEXT = 'text'
    BOLD = 'bold_text'
    ITALIC = 'italic text'
    CODE = 'code text'
    LINK = 'link format'
    IMAGE = 'image format'

class TextNode():
    def __init__(self, text, text_type, url = None):
        self.text = text
        self.text_type = text_type 
        self.url = url 

    def __eq__(self, other):
        return (
                self.text == other.text
                and self.text_type == other.text_type
                and self.url == other.url
                )

    def __repr__(self):
        return f'TextNode({self.text}, {self.text_type.value}, {self.url}'
    

def text_node_to_html_node(text_node: TextNode)-> LeafNode:
    if not isinstance(TextType, text_node):
        raise Exception("text_node argument is not a class TextType instance") 
    
    node = text_node.text_type
    match node:
        case TextType.TEXT:
            return LeafNode(None, text_node.text)
        case TextType.BOLD:
            return LeafNode('b', text_node.text)
        case TextType.ITALIC:
            return LeafNode('i', text_node.text)
        case TextType.CODE:
            return LeafNode('code', text_type.text)
        case TextType.LINK:
            return LeafNode('a', text_type.text, text_type.url)
        case TextType.IMAGE:
            return LeafNode('img',None, text_type.url)
        case _:
            raise ValueError("Unknown text type: {node}")


def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:

    new_nodes = []
    for node in old_nodes:
        if node.text_type.name !== TEXT:
            new_nodes.append(node)
        if node.text_type.name == TEXT:
            split_node = helper(node.text)
        else:
            raise ValueError(f"text_type is not valid for {node}")

def helper(text: str) -> list[TextNode]:
    node_list = []

    parts = text.split('_')

    for i, part in enumerate(parts):
        if part =  "":
            continue
        if i % 2 == 0:
            node_list.append(TextNode(part, TextType.TEXT))

        else:
            node_list.append(TextNode(part, TextType.ITALIC))

    return node_list 

