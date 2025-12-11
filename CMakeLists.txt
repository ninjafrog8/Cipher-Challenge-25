cmake_minimum_required(VERSION 3.31)
project(Cipher_Challenge_25)

set(CMAKE_CXX_STANDARD 14)



add_library(core
    Util/util.cpp
        "Challenges/Challenge 9/9b.cpp"
)

add_executable(Playfair
    Classes/Playfair/playfair_cipher.cpp
)

target_link_libraries(Playfair PUBLIC core)

target_include_directories(core PUBLIC .)
