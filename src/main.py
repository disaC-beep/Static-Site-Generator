from textnode import TextNode

def main():
    node = TextNode('This is some anchor text.', 'bold text', 'http://www.google.com')
    return node

n = main()
print(n)
