from textnode import TextNode

def main():
    node = TextNode('This is some anchor text.' , 'LINK', 'http://www.google.com')
    return node

n = main()
print(n)
