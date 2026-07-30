import os
from setuptools import setup, Extension

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
C_CORE_DIR = os.path.abspath(os.path.join(BASE_DIR, '..', 'c_core'))

capi_ext = Extension(
    "capi_module",
    sources=[
        os.path.join(BASE_DIR, "capi_module.c"),
        os.path.join(C_CORE_DIR, "max_lib.c")
    ],
    include_dirs=[C_CORE_DIR]
)

setup(name="capi_module", ext_modules=[capi_ext])