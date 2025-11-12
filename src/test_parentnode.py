import unittest

from parentnode import ParentNode
from leafnode import LeafNode

class TestParentNode(unittest.TestCase):
    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )

    def test_to_html_with_multiple_children(self):
        node = ParentNode(
            "p",
            [
                LeafNode("b", "Bold text"),
                LeafNode(None, "Normal text"),
                LeafNode("i", "italic text"),
                LeafNode(None, "Normal text"),
            ],
        )
        self.assertEqual(
            node.to_html(),
            "<p><b>Bold text</b>Normal text<i>italic text</i>Normal text</p>"
        )

    def test_to_html_with_mixed_children(self):
        node = ParentNode(
            "div",
            [
                LeafNode("p", "Simple paragraph"),
                ParentNode("ul", [
                    LeafNode("li", "Item 1"),
                    LeafNode("li", "Item 2"),
                ]),
                LeafNode("span", "A span"),
            ],
        )
        self.assertEqual(
            node.to_html(),
            "<div><p>Simple paragraph</p><ul><li>Item 1</li><li>Item 2</li></ul><span>A span</span></div>"
        )

if __name__ == "__main__":
    unittest.main()
