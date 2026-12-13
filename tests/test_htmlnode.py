from src.htmlnode import (
        HTMLNode, 
        LeafNode, 
        ParentNode,
        )
import unittest


class TestHTMLNode(unittest.TestCase):
    def setUp(self):
        self.node = HTMLNode("a","This is a test node",None, {
            "href": "https://www.google.com", 
            "target": "_blank",
            })
       
    def test_prop_to_html(self):
        prop = 'href="https://www.google.com" target="_blank"' 
        self.assertNotEqual(self.node.props_to_html(), prop)
        self.assertNotEqual(self.node.props_to_html(), '')      

    def test_prop_to_html_not_equal(self):
        self.assertEqual(self.node.props_to_html(), ' href="https://www.google.com" target="_blank"')

    def test_leaf_to_html_p(self):
        node = LeafNode('p','This is a test node')
        self.assertEqual(node.to_html(), '<p>This is a test node</p>')
        node2 = LeafNode('h1','This is a test node')
        self.assertNotEqual(node.to_html(),node2.to_html())

    def test_to_html_with_children(self):
        child_node = LeafNode("span","child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_to_html_with_grandchildren(self):
        grandchildren_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchildren_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
                parent_node.to_html(),
                "<div><span><b>grandchild</b></span></div>",
                )

if __name__ == "__main__":
    unittest.main()
