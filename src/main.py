import sys
from copy_static import copy_static_to_public
from generate_page import generate_pages_recursive


def main():
    # Obtener basepath del argumento CLI, default "/"
    basepath = "/"
    if len(sys.argv) > 1:
        basepath = sys.argv[1]

    print(f"Starting static site generation with basepath: {basepath}")

    # Copiar archivos estáticos a docs
    copy_static_to_public("static", "docs")

    # Generar páginas recursivamente en docs
    generate_pages_recursive("content", "template.html", "docs", basepath)

    print("Site generation complete!")


if __name__ == "__main__":
    main()
