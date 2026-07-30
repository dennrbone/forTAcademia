#include "max_lib.h"
#include <math.h>

MaxResult find_max(const double* arr, int length) {
    MaxResult result;
    if (arr == 0 || length <= 0) {
        result.max_value = NAN;
        result.index = -1;
        return result;
    }
    double max_val = arr[0];
    int max_idx = 0;
    for (int i = 1; i < length; ++i) {
        if (arr[i] > max_val) {
            max_val = arr[i];
            max_idx = i;
        }
    }
    result.max_value = max_val;
    result.index = max_idx;
    return result;
}