#include <Python.h>

typedef struct TSLanguage TSLanguage;
const TSLanguage *tree_sitter_vb(void);

static PyObject *py_language(PyObject *self, PyObject *args) {
    return PyCapsule_New((void *)tree_sitter_vb(), "tree_sitter.Language", NULL);
}

static PyMethodDef methods[] = {
    {"language", py_language, METH_NOARGS, "Return tree-sitter VB language capsule."},
    {NULL, NULL, 0, NULL},
};

static struct PyModuleDef moduledef = {
    PyModuleDef_HEAD_INIT,
    "_binding",
    NULL,
    -1,
    methods,
};

PyMODINIT_FUNC PyInit__binding(void) {
    return PyModule_Create(&moduledef);
}
