//
// Created by tomas on 12/12/2025.
//


#include <iostream>
#include <fstream>
#include <sstream>
#include <string>

#include <utility>
#include <vector>
#include <map>
#include <algorithm>
#include <set>
#include <tuple>
#include <array>
#include <unordered_set>

struct Ciphertext;
using namespace std;

#define digram pair<char, char>
#define range(x, y) (int x = 0; x < y; x++)
#define uint unsigned int

class Properties
{
public:
    static map<digram, double>& get_digram_freq()
    {
        static map<digram, double> digram_freq = {
            {{'T','H'},1.52},
            {{'H','E'}, 1.28},
            {{'I','N'}, 0.94},
            {{'E','R'}, 0.94},
            {{'A','N'}, 0.82},
            {{'R','E'}, 0.68},
            {{'N','D'}, 0.63},
            {{'A','T'}, 0.59},
            {{'O','N'}, 0.57},
            {{'N','T'}, 0.56},
            {{'H','A'}, 0.56},
            {{'E','S'}, 0.56},
            {{'S','T'}, 0.55},
            {{'E','N'}, 0.55},
            {{'E','D'}, 0.53},
            {{'T','O'}, 0.52},
            {{'I','T'}, 0.50},
            {{'O','U'}, 0.50},
            {{'E','A'}, 0.47},
            {{'H','I'}, 0.46},
            {{'I','S'}, 0.46},
            {{'O','R'}, 0.43},
            {{'T','I'}, 0.34},
            {{'A','S'}, 0.33},
            {{'T','E'}, 0.27},
            {{'E','T'}, 0.19},
            {{'N','G'}, 0.18},
            {{'O','F'}, 0.16},
            {{'A','L'}, 0.09},
            {{'D','E'}, 0.09},
            {{'S','E'}, 0.08},
            {{'L','E'}, 0.08},
            {{'S','A'}, 0.06},
            {{'S','I'}, 0.05},
            {{'A','R'}, 0.04},
            {{'V','E'}, 0.04},
            {{'R','A'}, 0.04},
            {{'L','D'}, 0.02},
            {{'U','R'}, 0.02}
        };
        return digram_freq;
    }
};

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

    static vector<digram> create_digram_list(string text)
    {
        vector<digram> digram_list;
        for (int i = 0; i < text.length(); i += 2)
        {
            digram d = {text[i], text[i+1]};
            digram_list.push_back(d);
        }
        return digram_list;
    }

    static vector<digram> create_pair_list(string text)
    {
        vector<digram> pair_list;
        for (int i = 0; i < text.length() - 1; i++)
        {
            digram d = {text[i], text[i+1]};
            pair_list.push_back(d);
        }
        return pair_list;
    }
};

struct Ciphertext
{
    string text;

    vector<digram> digrams;
    vector<digram> pair_list;

    Ciphertext(string s)
    {
        text = std::move(s);
        digrams = Util::create_digram_list(text);
        pair_list = Util::create_pair_list(text);
    }

    Ciphertext(vector<digram> digrams) : digrams(std::move(digrams))
    {
        text.reserve(digrams.size() * 2);

        for (auto [first, second] : digrams)
        {
            text.push_back(first);
            text.push_back(second);
        }

        pair_list = Util::create_pair_list(text); // todo - maybe could be optimised by creating it using digrams (getting all the ones in between) | Also optimise maybe by creating this property as needed rather than on init

    }


    double assess_fitness() const
    {
        double fitness = 0;

        for (digram d : pair_list)
        {
            const double f = Properties::get_digram_freq()[d];

            fitness += f;
        }

        return fitness;
    }
};


struct Key
{

    struct v2 { uint x; uint y; v2() = default;
        v2(int i, int y);
    };

    array<char, 25> flat_key{};

    array<array<char, 5>, 5> key_matrix{};
    map<char, v2> char_pos {};

    explicit Key(const unordered_set<char>& key_set)
    {
        // todo maybe custom 'char' type or set type which ensures each letter occurs only once, or must be plaintext, etc
        int i = 0;
        for (const char c : key_set)
        {
            flat_key[i] = c;
            i++;
        }

        generate_key_matrix();
    }

    void generate_key_matrix()
    {
        for range(y, 5)
        {
            for range(x, 5)
            {
                const int i = y * 5 + x;
                char c = flat_key[i];
                key_matrix[y][x] = c;

                char_pos[c] = v2{x, y};
            }
        }
    }

    Ciphertext decode(const Ciphertext& text)
    {
        vector<digram> decoded_digrams;

        auto wrap = [](const uint z) { return (z - 1) % 5; };

        for (auto [first, second] : text.digrams)
        {

            v2 a = char_pos[first];
            v2 b = char_pos[second];

            char c, d;
            digram next;

            if (a.x != b.x && a.y != b.y) // RECTANGLE
            {
                c = key_matrix[a.y][b.x];
                d = key_matrix[b.y][a.x];

                next = {c, d};
            }

            else if (a.x == b.x) // COLUMN
            {
                c = key_matrix[wrap(a.y)][a.x];
                d = key_matrix[wrap(b.y)][b.x];

                next = {c, d};
            }

            else if (a.y == b.y) // ROW
            {
                c = key_matrix[a.y][wrap(a.x)];
                d = key_matrix[a.y][wrap(b.x)];

                next = {c, d};
            }
            decoded_digrams.push_back(next);
        }

        return decoded_digrams;

        // remember row/column shift is backwards (decrypting)

    }
};

struct Node
{
    double score;
    Key key;

    Node (const Ciphertext& text, const Key& key_ref)
    {
        key = key_ref;

        Ciphertext decrypted = key.decode(text);

        score = decrypted.assess_fitness();
    }
};

// class Playfair {
//     public:
//
//
// }



int main() {

    const Ciphertext text = Util::read_file("9b_plain.txt");

    cout << text.assess_fitness();

    return 0;
}