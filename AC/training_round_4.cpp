#include <bits/stdc++.h>

using namespace std;

int main() {
    int n;
    cin >> n;
    vector<pair<int, int>> a(n);
    for (auto& x : a) cin >> x.first >> x.second;
    reverse(a.begin(), a.end());

    set<pair<int, int>> cur_set;
    cur_set.insert(a[0]);
    for (int i = 1; i < n; i++) {
        set<pair<int, int>> temp_set;

        for (auto x : cur_set) {
            temp_set.insert({max(a[i].first, x.first - 1), max(a[i].second, x.second)});
            temp_set.insert({max(a[i].first, x.first), max(a[i].second, x.second - 1)});
        }

        cur_set = temp_set;
    }

    long res = LONG_MAX;
    for (auto x : cur_set) res = min(res, (long) x.first + x.second);

    cout << res << '\n';
}