typedef struct TSLanguage TSLanguage;
const TSLanguage *tree_sitter_vb_dotnet(void);

const TSLanguage *tree_sitter_vb(void) {
    return tree_sitter_vb_dotnet();
}
