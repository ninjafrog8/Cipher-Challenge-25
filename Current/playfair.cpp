//
// Created by tomas on 12/12/2025.
//


#include <iostream>
#include <fstream>
#include <sstream>
#include <string>

using namespace std;

class Util {
public:
    string read_file(string& filename) {
        ifstream file(filename);
        if (!file.is_open()) {
            // Handle error: file could not be opened
            return "";
        }
        stringstream buffer;
        buffer << file.rdbuf();
        return buffer.str();

    }
};

int main() {
    return 0;
}