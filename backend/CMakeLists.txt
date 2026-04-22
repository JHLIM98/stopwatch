cmake_minimum_required(VERSION 3.10)
project(stopwatch)

set(CMAKE_CXX_STANDARD 17)

add_library(stopwatch SHARED stopwatch.cpp)
