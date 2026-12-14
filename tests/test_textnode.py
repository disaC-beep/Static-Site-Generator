import unittest
from src.textnode import TextNode, TextType, text_node_to_html_node

class TestTextNode(unittest.TestCase):
    def setUp(self):
        self.node = TextNode(
                "This is a text node.", TextType.BOLD)
        self.node2 = TextNode(
                "This is a text node", TextType.TEXT
                )



    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

    def test_url_propert(self):
        node3 = TextNode("This is a text node", TextType.BOLD, "https://a.com")
        node4 = TextNode("This is a text node", TextType.BOLD)
        self.assertNotEqual(node3, node4)

        node6 = TextNode("This is a text node", TextType.BOLD, "https://a.com")
        self.assertEqual(node6, node3)
        
        node5 = TextNode("This is a text node.", TextType.TEXT, None)
        self.assertNotEqual(node5, self.node)

    def test_textType(self):
        node1 = TextNode("This is a text node.", TextType.TEXT)
        self.assertNotEqual(node1, self.node)

    def test_text(self):
        node = TextNode('This is a test node', TextType.TEXT)
        text_node = text_node_to_html_node(node)
        self.assertEqual(text_node.tag, None)
        self.assertEqual(text_node.value, 'This is a text node.')



    
if __name__ == "__main__":
    unittest.main()


