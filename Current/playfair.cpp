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
    static string read_file(string filename) {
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

    string text = Util::read_file("9b_plain.txt");

    return 0;
}