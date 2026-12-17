from enum import Enum
from src.htmlnode import LeafNode

class TextType(Enum):
    TEXT = ('text','')
    BOLD = ('bold_text','**')
    ITALIC = ('italic text','_')
    CODE = ('code text','`')
    LINK = ('link','[]()')
    IMAGE = ('image format','![]()')
    
    def __new__(cls, define, abriv):
        obj = object.__new__(cls)
        obj._value_ = define
        obj.abriv = abriv
        return obj
    @classmethod
    def _missing_(cls, value):
        for member in cls:
            if member.abriv == value:
                return member
        return None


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
        return f'TextNode("{self.text}", {self.text_type}, {self.url}'
    

def text_node_to_html_node(text_node: TextNode)-> LeafNode:
    if not isinstance(text_node.text_type,TextType):
        raise Exception(f"{text_node} argument is not a class TextType instance") 
    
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
            raise ValueError(f"Unknown text type: {node}")


def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    text_list = []
    for text in old_nodes:
        text_list.extend(text.split(delimiter))
    node_list = []
    for i,part in enumerate(text_list):
        '''
        if len(part)%2 != 0:
            raise ValueError(f'split text was even numbered: {part}')
            '''
        if part == "":
            continue
        if i % 2 == 0:
            node_list.append(TextNode(part,TextType.TEXT))
        else:
            node_list.append(TextNode(part,TextType(delimiter)))
    return node_list





                
