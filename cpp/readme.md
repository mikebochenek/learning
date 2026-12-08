# Intro
Motivated by newly released c++ documentary
Creating a makefile would be nice...

## Linux tools
~~~
g++ -std=c++17 -pthread -lpthread v11_features.cpp
g++ v11_features.cpp -lpthread
g++ -std=c++17 -O2  mandelbrot.cpp -lpng
~~~

## Windows tools
~~~
zig c++ .\v11_features.cpp
~~~

## other
- consider updating vs code run-on-save to run and compile!
~~~
{ "match": "\\.cpp$", "cmd": "zig c++ ${file} && a.exe" },
~~~
