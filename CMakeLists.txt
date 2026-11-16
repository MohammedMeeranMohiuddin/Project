
cmake_minimum_required(VERSION 3.25)

project(Project
    VERSION 1.0.0
    LANGUAGES C CXX
)

set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

include(FetchContent)

# Always obtain SDL3 from the declared repository instead of searching for an
# SDL3 package configuration on the host system.
set(FETCHCONTENT_TRY_FIND_PACKAGE_MODE NEVER)

FetchContent_Declare(
    SDL3
    GIT_REPOSITORY https://github.com/libsdl-org/SDL.git
    GIT_TAG release-3.2.0
    GIT_SHALLOW TRUE
)
FetchContent_MakeAvailable(SDL3)

add_executable(main
    src/main.cpp
)

target_link_libraries(main
    PRIVATE
        SDL3::SDL3
)
