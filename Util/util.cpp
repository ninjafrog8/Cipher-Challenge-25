//
// Created by tomas on 11/12/2025.
//

#include "common_lib.h"

using namespace std;

class Utils {
    public:
        static string read(const string& file_name) {
            ifstream File(file_name);

//            File.exceptions(ifstream::failbit | ifstream::badbit);

            string out = "";
            string line;

            while (getline (File, line)) {
                // Output the text from the file
                out += line + "\n";
            }

            File.close();

            return out;
        }

};
