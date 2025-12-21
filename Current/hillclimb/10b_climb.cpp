//
// Created by tomas on 20/12/2025.
//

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

struct Node;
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
#define random_unit_interval() uniform_real_dist(gen)

#define quad array<char, 4>
#define di array<char, 2>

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

	static vector<string> create_quadgram_list_string(string text)
	{
		vector<string> quadgram_list;
		for (int i = 0; i < text.length(); i += 4)
		{
			string d = text.substr(i, 4);

			quadgram_list.push_back(d);
		}
		return quadgram_list;
	}

	static vector<quad> create_quadgram_list(string text)
	{
		vector<quad> quadgram_list;
		for (int i = 0; i < text.length(); i += 4)
		{
			string d = text.substr(i, 4);

			quad q{};
			copy(d.begin(), d.end(), q.begin());

			quadgram_list.push_back(q);
		}
		return quadgram_list;
	}

	static vector<di> create_di_list(string text)
	{
		vector<di> digram_list;
		for (int i = 0; i < text.length(); i += 2)
		{
			di d = {text[i], text[i + 1]};
			digram_list.push_back(d);
		}
		return digram_list;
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


class Fitness
{
public:

	static constexpr long double source_size = 4247862903;
	static map<quad, long double> english_probability_logs;

	static long double calc(const long double count, const long double size) { return log10( count / size); }

	static void calculate_english_probability_logs()
	{

		// const string file_text = Util::read_file("english_quadgrams.txt");

		ifstream infile("english_quadgrams.txt");

		string q;
		double count;
		cout << "loading\n";
		while (infile >> q >> count)
		{
			const long double x = calc( count, source_size );

			quad q2{};
			copy(whole(q), q2.begin());

			english_probability_logs[q2] = x;
		}
		cout << "finished loading\n";

	}

	static vector<quad> get_quadgrams (const string& text)
	{
		vector<quad> quadgrams;
		for (int i = 0; i < text.length() - 3; i += 1)
		{
			string d = text.substr(i, 4);
			quad q{};
			copy(d.begin(), d.end(), q.begin());
			quadgrams.push_back(q);
		}
		return quadgrams;
	}

	static long double calculate_fitness(const string& text)
	{
		long double fitness = 0.0;
		for (quad q : get_quadgrams(text))
		{
			long double x = english_probability_logs[q];

			if (x == 0) { x = -10; }

			fitness += x;
		}
		return fitness;
	}
};

map<quad, long double> Fitness::english_probability_logs = {};

struct Ciphertext
{
	string text;

	vector<quad> quadgrams {};
	vector<di> digrams {};

	Ciphertext(string s)
	{
		text = std::move(s);
		// quadgrams = Util::create_quadgram_list_string(text);
		// pair_list = Util::create_pair_list(text);
	}

	Ciphertext(vector<quad>& groups_) : quadgrams(groups_)
	{
		text.reserve(groups_.size() * 4);

		for (const quad& s : quadgrams)
		{
			iter(c, s) { text.push_back(c); }
		}
	}

	Ciphertext(vector<di>& digrams_) : digrams(digrams_)
	{
		text.reserve(digrams_.size() * 2);

		for (const di& s : digrams)
		{
			iter(c, s) { text.push_back(c); }
		}

	}

	double assess_fitness() const
	{
		return Fitness::calculate_fitness(text);
		// double fitness = 0;
		//
		// for (di d : digrams)
		// {
		// 	pair<char, char> p = {d[0], d[1]};
		// 	const double f = Properties::get_digram_freq()[p];
		//
		// 	fitness += f;
		// }
		//
		// return fitness;
	}

	void init()
	{
		quadgrams = Util::create_quadgram_list(text);
		// digrams = Util::create_digram_list(text);
	}
};

struct v2
{
	uint x;
	uint y;
	v2() = default;

	v2(const int i, const int j) : x(static_cast<unsigned int>(i)), y(static_cast<unsigned int>(j))
	{
	}
};

const set<char> key_alphabet = {
	'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X',
	'Y', 'Z'
};

struct Key
{
	constexpr static const array<char, 26> key_alphabet_array = {
		'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W',
		'X', 'Y', 'Z'
	};

	map<quad, di> dict{};

	static vector<quad> quadgrams_unique;
	static int unique_quadgram_count;

	// karr flat_key{};
	//
	// array<array<char, 5>, 5> key_matrix{};
	// map<char, v2> char_pos{};

	bool operator==(const Key& other) const { return dict == other.dict; }

	explicit Key(const map<quad, di>& dict_) : dict(dict_) {}

	explicit Key(const string& s)
	{
		vector<di> digram_list = Util::create_di_list(s);

		for range(i, Key::unique_quadgram_count)
		{
			dict[quadgrams_unique[i]] = digram_list[i];
		}
	}

	string to_string()
	{
		string s = "";
		for (auto [a, b] : dict)
		{
			// for (char c : a) { s += c; }
			for (char c : b) { s += c; }
			// s.push_back('\n');
		}
		return s;
	}

	Ciphertext decode(const Ciphertext& text)
	{
		vector<di> decoded_digrams;

		for (quad q : text.quadgrams)
		{
			decoded_digrams.push_back(dict[q]);
		}

		return {decoded_digrams};

	}

	static di random_digram()
	{
		di d;
		for range(i, 2) { d[i] = key_alphabet_array[random_range(25)]; }
		return d;
	}

	static map<quad, di> start_dict()
	{
		map<quad, di> dict;

		for (quad q : Key::quadgrams_unique)
		{
			dict[q] = random_digram();
		}
		return dict;
	}

	static map<quad, di> start_dict_text(const Ciphertext text)
		{
			map<quad, di> dict;

		map<quad, int> freq;

		for (quad q : text.quadgrams)
		{
			freq[q]++;
		}

		vector<quad> sorted_quadgrams {};
		sorted_quadgrams.reserve(Key::unique_quadgram_count);
		for (auto [k, v] : freq) { sorted_quadgrams.push_back(k); }

		sort(sorted_quadgrams.begin(), sorted_quadgrams.end(), [&](const quad& a, const quad& b) { return freq[a] > freq[b]; });

		vector<di> sorted_digrams {};

		ifstream infile("english_pairs.txt");

		string d;
		while (infile >> d)
		{
			di n = {d[0], d[1]};

			sorted_digrams.push_back(n);
		}

		for range(i, Key::unique_quadgram_count)
		{
			// string basic_string(whole(sorted_quadgrams[i]));
			// if (basic_string == "2CKS")
			// {
			// 	cout << string(whole(sorted_digrams[i])) << "\n";
			// }

			dict[sorted_quadgrams[i]] = sorted_digrams[i];
		}

		return dict;
	}

	Key mutate() //todo swap keys
	{
		map<quad, di> current = dict;

		// int swap_index = random_range(Key::unique_quadgram_count);
		//
		// current[Key::quadgrams_unique[swap_index]] = random_digram();

		int swap_index = random_range(Key::unique_quadgram_count);
		int swap_index2 = random_range(Key::unique_quadgram_count);

		swap(current[Key::quadgrams_unique[swap_index]], current[Key::quadgrams_unique[swap_index2]]);

		return Key(current);
	}

	Key() : Key(start_dict())
	{
	}

	Key(const Ciphertext& text) : Key(start_dict_text(text)) {}
};

vector<quad> Key::quadgrams_unique = {};
int Key::unique_quadgram_count = -1;

struct Node
{

	unsigned long long int id = 0;

	double score = -1;
	Key key;

	explicit Node(Key key_ref) : key(std::move(key_ref))
	{
		id = rand();
	}

	explicit Node(Key key_ref, const Ciphertext& text) : Node(key_ref)
	{
		evaluate(text);
	}

	Node() : key(Key()) {};

	static Node random_key (const Ciphertext& text)
	{
		return Node(Key(), text);
	};

	double evaluate(const Ciphertext& text)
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

	bool operator==(const Node& other) const { return key == other.key; }

	vector<Node> explore(uint width, set<Node>& explored, const Ciphertext& text)
	{
		vector<Node> nodes = {*this};
		nodes.reserve(width + 1);

		for range(i, width)
		{
			Node n = mutate_unique(explored, text);

			Util::sorted_insert_into(n, nodes);
		}
		return nodes;
	}


	Node mutate_unique(set<Node>& explored, const Ciphertext& text)
	{
		while (true)
		{
			Node next = Node(key.mutate());

			if (not contains(explored, next))
			{
				next.evaluate(text);
				explored.insert(next);
				return next;
			};
		}
	}
};

class Hillclimbing
{
public:
	static const uint WIDTH = 20;
	set<Node> explored_nodes;

	Node active;

	const Ciphertext& text;

	explicit Hillclimbing(const Ciphertext& text_) : text(text_)
	{

	}

	//void new_actives() { active = Node::random_key(text); };
	void new_actives() { active = Node(Key(text), text); };

	void shotgun()
	{

		new_actives();

		Node best_node = active;

		int rounds = 0;

		const double DECAY = 0.995;

		double last_best = 0;

		double momentum = 20;

		while (true)
		{
			cout << best_node.score << " " << best_node.key.to_string() << " " << active.score << " " << active.key.to_string() << " "  << momentum << "\n";

			if (momentum < 10)
			{
				momentum = 20;
				new_actives();
			}


			vector<Node> newly_searched = active.explore(WIDTH, explored_nodes, text);
			active = newly_searched[0];

			if (active.score > best_node.score)
			{
				best_node = active;
			};

			if (active.score > last_best)
			{
				momentum += (active.score - last_best);
			}

			momentum *= DECAY;

			last_best = active.score;

			rounds += 1;
		}
	}

	void simulated_annealing()
	{
		new_actives();

		for (int temperature = 10; temperature >= 0; temperature -= 1)
		{
			for range(a, 10)
			{
				for range(b, 1000)
				{
					Node child = active.mutate_unique(explored_nodes, text);


					// -100 -400
					double diff = child.score - active.score;

					if (diff > 0) // child is better
					{
						active = child;
					}
					else // child is worse
					{
						double p = exp((diff) / temperature);

						double r = random_unit_interval();

						// cout << r << " " << p << "\n";

						if (r < p) { active = child; }
					}
				}

				cout << active.score << " " << active.key.to_string() << " " << temperature << "\n";
			}

			cout << active.key.decode(text).text << "\n";
		}
	}
};


int main()
{
	const string ciphertext = Util::read_file("10b_plain.txt");

	Ciphertext encrypted = ciphertext;
	encrypted.init();

	vector<quad> quads = Util::create_quadgram_list(ciphertext);
	set<quad> unique_quads {};

	for (quad q : quads) { unique_quads.insert(q);}
	for (quad q : unique_quads) { Key::quadgrams_unique.push_back(q); }//cout << string(whole(q)) << "\n";}
	Key::unique_quadgram_count = Key::quadgrams_unique.size();
	// cout << Key::unique_quadgram_count;

	Fitness::calculate_english_probability_logs();
	// cout << Fitness::calculate_fitness("ATTACKTHEEASTWALLOFTHECASTLEATDAWN");


	Key k = Key(encrypted);
	cout << k.decode(encrypted).text << "\n";

	Hillclimbing hillclimbing(encrypted);

	// hillclimbing.shotgun();
	hillclimbing.simulated_annealing();


	return 0;
}
