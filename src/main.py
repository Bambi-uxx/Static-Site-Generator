from textnode import TextNode, TextType
from copy_static import copy_static_to_public
from generate_page import generate_pages_recursive


def main():
    print("Starting static site generation...")

    copy_static_to_public()

    generate_pages_recursive("content", "template.html", "public")

    print("Site generation complete!")

if __name__ == "__main__":
    main()
