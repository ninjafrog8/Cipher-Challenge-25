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
#include <cmath>
#include <unordered_set>
#include <random>
#include <ctime>

struct Ciphertext;
using namespace std;

#define digram pair<char, char>
#define range(x, y) (int x = 0; x < y; x++)

#define whole(x) x.begin(), x.end()

#define iter(x, y) for (auto x : y)
#define copy_to(x, y) copy(whole(x), y.begin())

#define uint unsigned int
#define karr array<char, 25>

#define contains(y, x) (y.find(x) != y.end())

#define random() uniform_dist(gen)
#define random_range(x) uniform_int_distribution<int>(0, x)(gen)

random_device rd;
mt19937 gen(rd());

// Uniform distribution for integers between 1 and 100
uniform_int_distribution<uint> uniform_dist(1, 100);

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

    Ciphertext(vector<digram>& digrams_) : digrams(digrams_)
    {
        text.reserve(digrams_.size() * 2);

        for (auto [first, second] : digrams_)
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

struct v2{
    uint x;
    uint y;
    v2() = default;
    v2(const int i, const int j) : x(static_cast<unsigned int>(i)), y(static_cast<unsigned int>(j)) {}
};

const set<char> key_alphabet = {'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z'};

struct Key
{
    constexpr static const karr key_alphabet_array = {'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z'};


    karr flat_key{};

    array<array<char, 5>, 5> key_matrix{};
    map<char, v2> char_pos {};

    bool operator==(const Key& other) const { return flat_key == other.flat_key; }

    explicit Key(const string& s)
    {
        set<char> added = {};

        int i = 0;

        auto add = [&](const char c)
        {
            if (added.find(c) == added.end() && key_alphabet.find(c) != key_alphabet.end())
            {
                flat_key[i] = c;
                added.insert(c);
                i++;
            }
        };

        // todo maybe custom 'char' type or set type which ensures each letter occurs only once, or must be plaintext, etc

        for (const char c : s)
        {
            add(c);
        }

        if (i < 25)
        {
            for (const char c : key_alphabet)
            {
                add(c);
            }
        }


        generate_key_matrix();
    }

    explicit Key(const karr& flat_key_) : flat_key(flat_key_)
    {
        generate_key_matrix();
    }

    string to_string() const { return string(whole(flat_key)); }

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

        auto wrap = [](const uint z) -> uint
        {
            int n = z - 1;
            if (n < 0 ) { return 4;}
            return n;
        };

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

        return {decoded_digrams};

        // remember row/column shift is backwards (decrypting)

    }

    static karr random_key_array () {
        karr key;

        copy(whole(Key::key_alphabet_array), key.begin());

        shuffle(whole(key), random_device{});

        return key;
    }

    Key mutate(uint swaps) {
        karr current{};
        karr last{};

        copy_to(flat_key, current);
        copy_to(current, last);

        for range(i, swaps)
        {
            int a = random() % 25;
            int b = random() % 25;

            current[a] = last[b];
            current[b] = last[a];

            copy_to(current, last);
        }

        return Key(current);
    }

    Key () : Key(random_key_array()) {}
};



 struct Node
 {
     static int SWAPS;

     unsigned long long int id = 0;

     double score = -1;
     Key key;

     explicit Node (Key key_ref) : key(std::move(key_ref))
     {
         id = rand();
     }

     explicit Node (Key key_ref, const Ciphertext& text) : Node(key_ref)
     {
         evaluate(text);
     }

     // Node (const Node& other) : Node(other.key)
     // {
     //     id = other.id;
     //     score = other.score;
     // }

     double evaluate (const Ciphertext& text)
     {
         Ciphertext decrypted = key.decode(text);

         score = decrypted.assess_fitness();
         return score;
     }

     bool operator<(const Node& other) const
     {
        if (score == other.score) { return id < other.id; }

         return score > other.score;
     }
     bool operator>(const Node& other) const
     {
         if (score == other.score) { return id < other.id; }

         return score > other.score;
     }


     bool operator==(const Node& other) const { return key == other.key; }

     static vector<Node> sort_and_prune (vector<Node>& nodes, uint keep) {
         sort(whole(nodes));

         int n = nodes.size() - keep;
         for range(i, n) nodes.pop_back();

         return nodes;
     }

     vector<Node> explore (uint width, uint keep, set<Node>& explored, const Ciphertext& text) {
         vector<Node> nodes;
         nodes.reserve(width);

         for range(i, width) {
             Node n = mutate_unique(explored, Node::SWAPS, text);

             // n.evaluate(text);

             nodes.push_back(n);
         }

         return sort_and_prune(nodes, keep);

     }


     vector<Node> explore_depth (uint width, uint keep, uint depth, set<Node>& explored, const Ciphertext& text) {
         if (depth == 0) return { *this } ;

         vector<Node> nodes = explore(width, keep, explored, text);

         const vector<Node> &found = search(nodes, width, keep, depth - 1, text, explored);
         return found;
     }

     static vector<Node> search (const vector<Node>& search_nodes, uint width, uint keep, uint depth, const Ciphertext& text, set<Node>& explored) {
         vector<Node> new_nodes {};

         for (Node current_node : search_nodes)
         {

             vector<Node> current = current_node.explore_depth(width, keep, depth, explored, text);

             for (Node& add : current) { new_nodes.push_back(add); }
         }

        return sort_and_prune(new_nodes, keep);
     }

     Node mutate_unique (set<Node>& explored, uint swaps, const Ciphertext& text) {

        while (true)
        {
            Node next = Node(key.mutate(swaps));

            // cout << next.key.to_string() << "\n";

            if (not contains(explored, next))
            {
                next.evaluate(text);
                explored.insert(next);
                return next;
            };
        }

     }
 };

 int Node::SWAPS = 2;


class Hillclimbing {
     public:
        static const uint KEEP = 20;
//        static const uint KEEP_SEARCH = 3;
        static const uint WIDTH = 20;
        set<Node> explored_nodes;

        uint search_updates = 3;

        vector<Node> active_nodes; //todo really be 'list' not vector (list has better insert and sort functions)

        void climb (const Ciphertext& text) {

            auto new_actives = [&]()
            {
                active_nodes= {KEEP, Node(Key(), text)};
            };
            new_actives();

            Node best_node = active_nodes[0];

            int rounds = 0;

            const uint MAX_TEMPERATURE = 200;
            const double DECAY = 0.99;
            double temperature = MAX_TEMPERATURE;

            double last_best = 0;

            double predict_slope = 0;

            while (true)
            {
                cout << best_node.score << " " << best_node.key.to_string() << " " << active_nodes[0].score << " " << active_nodes[0].key.to_string() <<  " " << temperature << "\n";

                // uint depth = pow(KEEP - search_updates, dryness) + 1;

                uint depth = 1;


                if (temperature < 5)
                {
                    temperature = 5;
                }

                //int r = round((temperature / MAX_TEMPERATURE) * (active_nodes.size()));

                double s = active_nodes.size();
                int r = min(s, temperature);

                uint rank = random_range(r);

                vector<Node> explore = {active_nodes[rank]};

                vector<Node> newly_searched = active_nodes[rank].explore_depth(WIDTH, KEEP, depth, explored_nodes, text);

                newly_searched = Node::sort_and_prune(newly_searched, KEEP);

                iter(node, newly_searched) { active_nodes.push_back(node); }

                sort(whole(active_nodes));
//                active_nodes = Node::sort_and_prune(active_nodes, MAX_TEMPERATURE);

                // todo probably gets stuck because eg 'top 200' nodes may all have pretty much the same score (ruining the point of randomness) (eg 191.741, 190.38, etc)

                if (best_node.score < active_nodes[0].score)
                {
                    best_node = active_nodes[0];
                };

                // temperature = temperature * DECAY;x
                // predict_slope += 5 * ( best_node.score - last_best ) ;

                // temperature = 100 - (5 * (best_node.score - last_best));

                // temperature = ((800 - best_node.score) / 800) * MAX_TEMPERATURE;

                if ( best_node.score > last_best )
                {
                    predict_slope += temperature;
                }

                predict_slope *= DECAY;

                temperature = MAX_TEMPERATURE - predict_slope;

                last_best = best_node.score;


                rounds += 1;
            }
        }
};



int main() {

    // const Ciphertext encrypted = Util::read_file("9b_plain.txt");
    const Ciphertext encrypted = Util::read_file("playfair_sample_plain.txt");

    Hillclimbing hillclimbing;

    hillclimbing.climb(encrypted);

//     Node k = Node(Key("GEQRMULKNOTCWDVHPXFZABSIY"));
//     cout << k.key.decode(encrypted).text << k.evaluate(encrypted);

    return 0;
}