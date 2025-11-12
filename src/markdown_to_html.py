from textnode import TextNode, TextType
from text_to_textnodes import text_to_textnodes
from text_node_converter import text_node_to_html_node
from parentnode import ParentNode
from leafnode import LeafNode
from markdown_blocks import block_to_block_type, BlockType, markdown_to_blocks

def text_to_children(text):
    text_nodes = text_to_textnodes(text)

    children = []
    for text_node in text_nodes:
        html_node = text_node_to_html_node(text_node)
        children.append(html_node)
    return children

def paragraph_to_html_node(block):
    text = block.replace("\n", " ")
    children = text_to_children(text)
    return ParentNode("p", children)

def heading_to_html_node(block):
    level = 0
    for char in block:
        if char == "#":
            level += 1
        else:
            break
    text = block[level +1:]
    children = text_to_children(text)
    return ParentNode(f"h{level}", children)

def code_to_html_node(block):
    code_text = block[4:-3]
    code_node = LeafNode("code", code_text)
    return ParentNode("pre", [code_node])

def quote_to_html_node(block):
    lines = block.split("\n")
    clean_lines = []
    for line in lines:
        clean_lines.append(line[1:].strip())

    text = "\n".join(clean_lines)
    children = text_to_children(text)
    return ParentNode("blockquote", children)

def unordered_list_to_html_node(block):
    lines = block.split("\n")

    list_items = []
    for line in lines:
        text = line[2:]
        children = text_to_children(text)
        list_item = ParentNode("li", children)
        list_items.append(list_item)

    return ParentNode("ul", list_items)


def ordered_list_to_html_node(block):
    lines = block.split("\n")

    list_items = []
    for line in lines:
        text = line.split(". ", 1)[1]
        children = text_to_children(text)
        list_item = ParentNode("li", children)
        list_items.append(list_item)

    return ParentNode("ol", list_items)


def markdown_to_html_node(markdown):
    blocks = markdown_to_blocks(markdown)

    block_nodes = []
    for block in blocks:
        block_type = block_to_block_type(block)

        if block_type == BlockType.PARAGRAPH:
            node = paragraph_to_html_node(block)
        elif block_type == BlockType.HEADING:
            node = heading_to_html_node(block)
        elif block_type == BlockType.CODE:
            node = code_to_html_node(block)
        elif block_type == BlockType.QUOTE:
            node = quote_to_html_node(block)
        elif block_type == BlockType.UNORDERED_LIST:
            node = unordered_list_to_html_node(block)
        elif block_type == BlockType.ORDERED_LIST:
            node = ordered_list_to_html_node(block)

        block_nodes.append(node)

    return ParentNode("div", block_nodes)
