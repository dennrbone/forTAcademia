clang -dynamiclib -o libmax.dylib max_lib.c -lm -fvisibility=default -O2
echo "libmax.dylib built successfully"