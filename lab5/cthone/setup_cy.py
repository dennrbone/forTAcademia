import os
from setuptools import setup, Extension
from Cython.Build import cythonize

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
C_CORE_DIR = os.path.abspath(os.path.join(BASE_DIR, '..', 'c_core'))

ext = Extension(
    "cython_wrapper",
    sources=[
        os.path.join(BASE_DIR, "wrapper.pyx"),
        os.path.join(C_CORE_DIR, "max_lib.c")
    ],
    include_dirs=[C_CORE_DIR]
)

setup(ext_modules=cythonize(ext, language_level="3"))