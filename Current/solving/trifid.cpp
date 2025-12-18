//
// Created by tomas on 18/12/2025.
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

struct Node;
struct Ciphertext;
using namespace std;

#define digram pair<char, char>
#define range(x, y) (int x = 0; x < y; x++)

#define whole(x) x.begin(), x.end()

#define iter(x, y) for (auto x : y)
#define copy_to(x, y) copy(whole(x), y.begin())

#define uint unsigned int
#define karr array<char, 26>

#define contains(y, x) (y.find(x) != y.end())

#define random() uniform_dist(gen)
#define random_range(x) uniform_int_distribution<int>(0, x)(gen)
#define random_unit_interval() uniform_real_dist(gen)

random_device rd;
mt19937 gen(rd());

// Uniform distribution for integers between 1 and 100
uniform_int_distribution<uint> uniform_dist(1, 100);
uniform_real_distribution<double> uniform_real_dist(0, 1);

class Properties
{
public:
	static map<digram, double>& get_digram_freq()
	{
		static map<digram, double> digram_freq = {
			{{'T', 'H'}, 1.52},
			{{'H', 'E'}, 1.28},
			{{'I', 'N'}, 0.94},
			{{'E', 'R'}, 0.94},
			{{'A', 'N'}, 0.82},
			{{'R', 'E'}, 0.68},
			{{'N', 'D'}, 0.63},
			{{'A', 'T'}, 0.59},
			{{'O', 'N'}, 0.57},
			{{'N', 'T'}, 0.56},
			{{'H', 'A'}, 0.56},
			{{'E', 'S'}, 0.56},
			{{'S', 'T'}, 0.55},
			{{'E', 'N'}, 0.55},
			{{'E', 'D'}, 0.53},
			{{'T', 'O'}, 0.52},
			{{'I', 'T'}, 0.50},
			{{'O', 'U'}, 0.50},
			{{'E', 'A'}, 0.47},
			{{'H', 'I'}, 0.46},
			{{'I', 'S'}, 0.46},
			{{'O', 'R'}, 0.43},
			{{'T', 'I'}, 0.34},
			{{'A', 'S'}, 0.33},
			{{'T', 'E'}, 0.27},
			{{'E', 'T'}, 0.19},
			{{'N', 'G'}, 0.18},
			{{'O', 'F'}, 0.16},
			{{'A', 'L'}, 0.09},
			{{'D', 'E'}, 0.09},
			{{'S', 'E'}, 0.08},
			{{'L', 'E'}, 0.08},
			{{'S', 'A'}, 0.06},
			{{'S', 'I'}, 0.05},
			{{'A', 'R'}, 0.04},
			{{'V', 'E'}, 0.04},
			{{'R', 'A'}, 0.04},
			{{'L', 'D'}, 0.02},
			{{'U', 'R'}, 0.02}
		};
		return digram_freq;
	}
};

class Util
{
public:
	static string read_file(string filename)
	{
		ifstream file(filename);
		if (!file.is_open())
		{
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
			digram d = {text[i], text[i + 1]};
			digram_list.push_back(d);
		}
		return digram_list;
	}

	static vector<digram> create_pair_list(string text)
	{
		vector<digram> pair_list;
		for (int i = 0; i < text.length() - 1; i++)
		{
			digram d = {text[i], text[i + 1]};
			pair_list.push_back(d);
		}
		return pair_list;
	}

	template <typename T>
	static void sorted_insert_into(T& value, vector<T>& sorted_vector)
	{
		auto pos = lower_bound(whole(sorted_vector), value);

		sorted_vector.insert(pos, value);
	};

	template <typename T>
	static void sorted_insert_into_k(T& value, vector<T>& sorted_vector, const long long k)
	{
		sorted_insert_into(value, sorted_vector);

		if (sorted_vector.size() > k)
		{
			sorted_vector.pop_back();
		}
	};

	template <typename T>
	static void sorted_merge_into(vector<T>& from, vector<T>& into)
	{
		for (T val : from) { sorted_insert_into<T>(val, into); }
	}

	template <typename T>
	static void sorted_merge_into_keep(vector<T>& from, vector<T>& into, const long long keep)
	{
		for (T val : from) { sorted_insert_into_k<T>(val, into, keep); }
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

		pair_list = Util::create_pair_list(text);
		// todo - maybe could be optimised by creating it using digrams (getting all the ones in between) | Also optimise maybe by creating this property as needed rather than on init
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

struct v3
{
	uint x;
	uint y;
	uint z;
	v3() = default;

	v3(const int u, const int v, const int w) : x(static_cast<unsigned int>(u)), y(static_cast<unsigned int>(v)), z(static_cast<unsigned int>(w))
	{
	}
};

const set<char> key_alphabet = {
	'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X',
	'Y', 'Z'
};

struct Key
{
	constexpr static const karr key_alphabet_array = {
		'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W',
		'X', 'Y', 'Z'
	};

	const int KEY_SIZE = 26;

	karr flat_key{};

	array<array<array<char, 3>, 3>, 3> key_matrix{};

	map<char, v3> char_pos{};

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

		for (const char c : s)
		{
			add(c);
		}

		if (i < KEY_SIZE - 1)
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

	void generate_key_matrix()
	{
		for range(z, 3)
		{
			for range(y, 3)
			{
				for range(x, 3)
				{
					if (z == 2 && y == 2 && x == 2) { return; }

					constexpr int SECTION_SIZE = 9;
					const int i = y * 3 + x;

					char c = flat_key[i + (z * SECTION_SIZE)];
					key_matrix[z][y][x] = c;

					char_pos[c] = v3{x, y, z};
				}
			}
		}
	}

	string to_string() const { return string(whole(flat_key)); }

	Ciphertext decode(const Ciphertext& text) 
	{

		constexpr int GROUP_SIZE = 5;


#define group array<char, GROUP_SIZE>
#define trigraph array<char, 3>
#define table array<array<int, GROUP_SIZE>, 3>

		// vector<group> decoded_groups;

		// auto wrap = [](const uint z) -> uint
		// {
		// 	int n = z - 1;
		// 	if (n < 0) { return 4; }
		// 	return n;
		// };

		string decoded_text;

		for (int i = 0; i + GROUP_SIZE < text.digrams.size(); i += GROUP_SIZE)
		{
			group encrypted_group{};
			table this_table{};
			copy(text.text.begin() + (i * GROUP_SIZE), text.text.begin() + ((i + 1) * GROUP_SIZE), encrypted_group.begin());


			for range(j, GROUP_SIZE)
			{

				char this_char = encrypted_group[j];

				v3 t = char_pos[this_char];
				array<uint, 3> this_pos = {t.z, t.y, t.x};

				for range(p, 3)
				{
					int k = (j * 3) + p;
					int x = k % GROUP_SIZE;
					int y = floor(k / GROUP_SIZE);

					this_table[y][x] = this_pos[p];
				}
			}

			// for range(x, GROUP_SIZE)
			// {
			// 	char c = encrypted_group[x];
			// 	this_table[0][x] = char_pos[c].z;
			//
			// 	this_table[1][x] = char_pos[c].y;
			//
			// 	this_table[2][x] = char_pos[c].z;
			// }

			for range(x, GROUP_SIZE)
			{

				// eg where 123 = M,   1 is z, 2 is the y, 3 is the x
				v3 pos = {this_table[2][x], this_table[1][x], this_table[0][x]};

				char c = key_matrix[pos.z][pos.y][pos.x];

				decoded_text.push_back(c);
			}

		}

		return decoded_text;

	}

	static karr random_key_array()
	{
		karr key;

		copy(whole(Key::key_alphabet_array), key.begin());

		shuffle(whole(key), random_device{});

		return key;
	}

	Key mutate(uint swaps)
	{
		karr current{};
		karr last{};

		copy_to(flat_key, current);
		copy_to(current, last);

		for range(i, swaps)
		{
			int a = random() % KEY_SIZE;
			int b = random() % KEY_SIZE;

			current[a] = last[b];
			current[b] = last[a];

			copy_to(current, last);
		}

		return Key(current);
	}

	Key() : Key(random_key_array())
	{
	}
};

//
// struct Node
// {
// 	static int SWAPS;
//
// 	unsigned long long int id = 0;
//
// 	double score = -1;
// 	Key key;
//
// 	explicit Node(Key key_ref) : key(std::move(key_ref))
// 	{
// 		id = rand();
// 	}
//
// 	explicit Node(Key key_ref, const Ciphertext& text) : Node(key_ref)
// 	{
// 		evaluate(text);
// 	}
//
// 	Node() : key(Key()) {};
//
// 	static Node random_key (const Ciphertext& text)
// 	{
// 		return Node(Key(), text);
// 	};
//
// 	double evaluate(const Ciphertext& text)
// 	{
// 		Ciphertext decrypted = key.decode(text);
//
// 		score = decrypted.assess_fitness();
// 		return score;
// 	}
//
// 	bool operator<(const Node& other) const
// 	{
// 		if (score == other.score) { return id < other.id; }
//
// 		return score > other.score;
// 	}
//
// 	bool operator==(const Node& other) const { return key == other.key; }
//
// 	vector<Node> explore(uint width, set<Node>& explored, const Ciphertext& text)
// 	{
// 		vector<Node> nodes = {*this};
// 		nodes.reserve(width + 1);
//
// 		for range(i, width)
// 		{
// 			Node n = mutate_unique(explored, Node::SWAPS, text);
//
// 			Util::sorted_insert_into(n, nodes);
// 		}
// 		return nodes;
// 	}
//
//
// 	Node mutate_unique(set<Node>& explored, uint swaps, const Ciphertext& text)
// 	{
// 		while (true)
// 		{
// 			Node next = Node(key.mutate(swaps));
//
//
// 			if (not contains(explored, next))
// 			{
// 				next.evaluate(text);
// 				explored.insert(next);
// 				return next;
// 			};
// 		}
// 	}
// };
//
// int Node::SWAPS = 1;
//
// class Hillclimbing
// {
// public:
// 	static const uint WIDTH = 20;
// 	set<Node> explored_nodes;
//
// 	Node active;
//
// 	const Ciphertext& text;
//
// 	explicit Hillclimbing(const Ciphertext& text_) : text(text_) {}
//
// 	void new_actives() { active = Node::random_key(text); };
//
// 	void shotgun()
// 	{
//
// 		new_actives();
//
// 		Node best_node = active;
//
// 		int rounds = 0;
//
// 		const double DECAY = 0.995;
//
// 		double last_best = 0;
//
// 		double momentum = 20;
//
// 		while (true)
// 		{
// 			cout << best_node.score << " " << best_node.key.to_string() << " " << active.score << " " << active.key.to_string() << " "  << momentum << "\n";
//
// 			if (momentum < 10)
// 			{
// 				momentum = 20;
// 				new_actives();
// 			}
//
//
// 			vector<Node> newly_searched = active.explore(WIDTH, explored_nodes, text);
// 			active = newly_searched[0];
//
// 			if (active.score > best_node.score)
// 			{
// 				best_node = active;
// 			};
//
// 			if (active.score > last_best)
// 			{
// 				momentum += (active.score - last_best);
// 			}
//
// 			momentum *= DECAY;
//
// 			last_best = active.score;
//
// 			rounds += 1;
// 		}
// 	}
//
// 	void simulated_annealing()
// 	{
// 		new_actives();
//
// 		for (int temperature = 10; temperature >= 0; temperature -= 1)
// 		{
// 			for range(j, 10000)
// 			{
// 				Node child = active.mutate_unique(explored_nodes, Node::SWAPS, text);
//
// 				double diff = child.score - active.score;
//
// 				if (diff > 0) // child is better
// 				{
// 					active = child;
// 				}
// 				else // child is worse
// 				{
// 					double p = exp((diff) / temperature);
//
// 					double r = random_unit_interval();
//
// 					// cout << r << " " << p << "\n";
//
// 					if (r < p) { active = child; }
// 				}
//
// 				cout << active.score << " " << active.key.to_string() << " " << temperature << "\n";
// 			}
//
// 		}
// 	}
// };


int main()
{
	// const Ciphertext encrypted = Util::read_file("9b_plain.txt");
	const Ciphertext encrypted = Util::read_file("playfair_sample_plain.txt");

	const Ciphertext test{"FMJFVOISSUFTFPUFEQQC"};

	auto k = Key("FELIXMARDSTBCGHJKNO");

	auto decoded = k.decode(test);

	return 0;
}
