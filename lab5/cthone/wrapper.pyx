from libc.stdlib cimport malloc, free

cdef extern from "max_lib.h":
    ctypedef struct MaxResult:
        double max_value
        int index
    MaxResult find_max(const double* arr, int length)

def py_find_max(list data):
    cdef int n = len(data)
    cdef double* arr = <double*>malloc(n * 8)  
    if not arr:
        raise MemoryError()
    cdef int i
    for i in range(n):
        arr[i] = data[i]
    
    cdef MaxResult res = find_max(arr, n)
    free(arr)
    return res.max_value, res.index