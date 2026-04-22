from setuptools import Extension, setup


vb_ext = Extension(
    "tree_sitter_vb._binding",
    sources=[
        "tree_sitter_vb/binding.c",
        "tree_sitter_vb/vb_shim.c",
        "vendor/tree-sitter-vb-dotnet/src/parser.c",
    ],
    include_dirs=["vendor/tree-sitter-vb-dotnet/src"],
)


setup(
    ext_modules=[vb_ext],
)
