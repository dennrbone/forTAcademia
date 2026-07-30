#include <Python.h>
#include <stdlib.h>
#include "max_lib.h"

static PyObject* py_find_max(PyObject* self, PyObject* args) {
    PyObject* py_list;
    if (!PyArg_ParseTuple(args, "O", &py_list) || !PyList_Check(py_list)) {
        PyErr_SetString(PyExc_TypeError, "Argument must be a list of floats");
        return NULL;
    }

    Py_ssize_t len = PyList_Size(py_list);
    double* c_arr = (double*)malloc(len * sizeof(double));
    if (!c_arr) return PyErr_NoMemory();

    for (Py_ssize_t i = 0; i < len; i++) {
        PyObject* item = PyList_GetItem(py_list, i);
        double val = PyFloat_AsDouble(item);
        if (PyErr_Occurred()) { free(c_arr); return NULL; }
        c_arr[i] = val;
    }

    MaxResult res = find_max(c_arr, (int)len);
    free(c_arr);

    return Py_BuildValue("di", res.max_value, res.index);
}

static PyMethodDef CapiMethods[] = {
    {"find_max", py_find_max, METH_VARARGS, "Find max in list"},
    {NULL, NULL, 0, NULL}
};

static struct PyModuleDef capimodule = {
    PyModuleDef_HEAD_INIT, "capi_module", NULL, -1, CapiMethods
};

PyMODINIT_FUNC PyInit_capi_module(void) {
    return PyModule_Create(&capimodule);
}