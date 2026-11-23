
cmake_minimum_required(VERSION 3.25)

project(Project
        VERSION 1.0.0
        LANGUAGES C CXX
)

set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

find_package(SDL3 CONFIG REQUIRED)
find_package(SDL3_image CONFIG REQUIRED)

add_executable(main
        src/main.cpp
        src/main.cpp
)

target_link_libraries(main
        PRIVATE
        SDL3::SDL3
        SDL3_image::SDL3_image
)
