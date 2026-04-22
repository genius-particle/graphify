from tree_sitter import Language, Parser


def test_tree_sitter_vb_module_importable():
    import tree_sitter_vb  # noqa: F401


def test_tree_sitter_vb_language_capsule_usable():
    import tree_sitter_vb

    lang = Language(tree_sitter_vb.language())
    parser = Parser(lang)
    tree = parser.parse(b"Module M\nEnd Module\n")
    assert tree.root_node is not None
