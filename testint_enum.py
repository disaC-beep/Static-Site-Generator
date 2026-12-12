from enum import Enum

class Text_Type(Enum):
    BOLD_TEXT = "bold text"
    TEXT = "text"
    LINK = "link"


def main():
    return f'TextType.LINK will return {Text_Type.LINK}\n
    TextType("bold text") will return {TextType("bold text")}\n'

node = f'what is there to do'
print(node)
