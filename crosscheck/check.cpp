// Independent game certificate: pair heap sizes greedily, then compare two cuts.
#include <algorithm>
#include <array>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>

struct Record {
    int a, start, period, sorted_start, sorted_period;
};

struct Row {
    int start, period;
    std::vector<int> offset;

    int partner(int b) const {
        const int i = b < start ? b : start + (b - start) % period;
        return b + offset[i];
    }
};

using Crossings = std::map<int, int>;

Crossings at_cut(const Crossings& open, int cut) {
    Crossings normalized;
    for (const auto& pair : open)
        normalized.emplace(pair.first - cut, pair.second - cut);
    return normalized;
}

int choose_partner(int a, int b, Crossings& open, const std::vector<Row>& lower) {
    const auto existing = open.find(b);
    if (existing != open.end()) {
        const int partner = existing->second;
        open.erase(existing);
        return partner;
    }
    // (a,b,c) cannot lose if a reduction of a wins, or a legal pass wins.
    std::vector<int> forbidden;
    forbidden.reserve(a + 1);
    for (const auto& row : lower) forbidden.push_back(row.partner(b));
    if (a != 0 || b != 0) forbidden.push_back(a ^ b);
    int c = b;
    while (open.count(c) || std::find(forbidden.begin(), forbidden.end(), c) != forbidden.end())
        ++c;
    if (b != c) open.emplace(c, b);
    return c;
}

// Smallest period of the infinite repetition of a block, from its longest border.
int period_of(const std::vector<int>& terms, int first) {
    const int n = static_cast<int>(terms.size()) - first;
    std::vector<int> prefix(n);
    for (int i = 1; i < n; ++i) {
        int j = prefix[i - 1];
        while (j > 0 && terms[first + i] != terms[first + j]) j = prefix[j - 1];
        if (terms[first + i] == terms[first + j]) ++j;
        prefix[i] = j;
    }
    const int candidate = n - prefix.back();
    return n % candidate == 0 ? candidate : n;
}

std::pair<int, int> tail(const std::vector<int>& terms, int boundary, int domain_start) {
    const int p = period_of(terms, boundary);
    int start = boundary;
    while (start > domain_start && terms[start - 1] == terms[start - 1 + p]) --start;
    return {start, p};
}

Row certify_row(const Record& record, const std::vector<Row>& lower) {
    const int a = record.a;
    int xor_alignment = 1;
    while (xor_alignment <= a) xor_alignment *= 2;
    int step = std::lcm(xor_alignment, record.period);
    int boundary = record.start;
    for (const auto& row : lower) {
        step = std::lcm(step, row.period);
        boundary = std::max(boundary, row.start);
    }
    // This slack is convenient, and is tested, not assumed to suffice.
    boundary += 2 * a + 16;
    std::vector<int> displacement;
    displacement.reserve(boundary + step);
    Crossings open, seed;
    for (int b = 0; b < boundary + step; ++b) {
        if (b == boundary) seed = at_cut(open, b);
        displacement.push_back(choose_partner(a, b, open, lower) - b);
    }
    if (at_cut(open, boundary + step) != seed)
        throw std::runtime_error("unequal normalized pairs at the two cuts");
    const auto full = tail(displacement, boundary, 0);
    if (full != std::make_pair(record.start, record.period))
        throw std::runtime_error("incorrect partner onset or minimum period");
    // Keep only the prefix and a single minimal period for later rows.
    Row row{full.first, full.second, {}};
    row.offset.assign(displacement.begin(), displacement.begin() + row.start + row.period);
    // In sorted triples (a <= b <= c), every negative offset means no answer.
    for (auto& value : displacement) if (value < 0) value = -1;
    const auto sorted = tail(displacement, boundary, a);
    if (sorted != std::make_pair(record.sorted_start, record.sorted_period))
        throw std::runtime_error("incorrect sorted onset or minimum period");
    return row;
}

void check_legal_moves(const std::vector<Row>& rows) {
    constexpr int bound = 24;
    constexpr int side = bound + 1;
    constexpr int size = side * side * side;
    std::array<std::vector<bool>, 2> loses{std::vector<bool>(size), std::vector<bool>(size)};
    auto index = [](int a, int b, int c) { return (a * side + b) * side + c; };
    for (int pass = 0; pass <= 1; ++pass)
        for (int a = 0; a <= bound; ++a)
            for (int b = 0; b <= bound; ++b)
                for (int c = 0; c <= bound; ++c) {
                    const int pos = index(a, b, c);
                    bool win = pass && a + b + c != 0 && loses[0][pos];
                    for (int i = 0; i < a && !win; ++i) win = loses[pass][index(i,b,c)];
                    for (int i = 0; i < b && !win; ++i) win = loses[pass][index(a,i,c)];
                    for (int i = 0; i < c && !win; ++i) win = loses[pass][index(a,b,i)];
                    loses[pass][pos] = !win;
                    if (pass && a < static_cast<int>(rows.size()) &&
                        (!win) != (rows[a].partner(b) == c))
                        throw std::runtime_error("disagreement with direct game-tree outcomes");
                }
    std::cout << "Pass and no-pass minimax verified on all " << size
              << " ordered triples with heaps 0.." << bound << ".\n";
}

int main(int argc, char** argv) {
    if (argc != 2) throw std::runtime_error("supply a destination for the derived offset bytes");
    std::vector<Row> rows;
    Record input{};
    while (std::cin >> input.a >> input.start >> input.period
                    >> input.sorted_start >> input.sorted_period) {
        if (input.a != static_cast<int>(rows.size()) || input.start < 0 || input.period < 1)
            throw std::runtime_error("rows must be consecutive from zero with positive periods");
        rows.push_back(certify_row(input, rows));
    }
    if (!std::cin.eof() || rows.empty()) throw std::runtime_error("incomplete input");
    std::cout << "Greedy matching certified every full and sorted row for a=0.."
              << rows.size() - 1 << ".\n";
    check_legal_moves(rows);
    std::ofstream out(argv[1], std::ios::binary);
    for (const auto& row : rows) {
        for (int displacement : row.offset) {
            if (displacement < -128 || displacement > 127)
                throw std::runtime_error("an exact displacement does not fit in a signed byte");
            out.put(static_cast<char>(static_cast<unsigned char>(displacement)));
        }
    }
    out.close();
    if (!out) throw std::runtime_error("could not write the derived offset bytes");
}
