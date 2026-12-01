#include <bits/stdc++.h>

using namespace std;

string ALPH = "abcdefghijklmnopqrstuvwxyz";

int main() {
    string s;
    cin >> s;

    long n = s.size();
    long rep;
    cin >> rep;

    long ans = 0;
    ans += (rep / 26) * n;  // Every letter gets used exactly once

    map<char, int> m;
    for (auto c : s) m[c]++;
    for (int i = 0; i < rep % 26; i++) ans += m[ALPH[(17 + i) % 26]];

    cout << ans << '\n';
}