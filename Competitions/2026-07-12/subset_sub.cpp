#include <bits/stdc++.h>

using namespace std;

int main() {
    int _;
    cin >> _;

    while (_--) {
        int n;
        cin >> n;

        vector<int> ans(n);

        // odd # on even indices, even # on odd indices
        for (int i = 0; i < n / 2; i++) {
            ans[2 * i] = 2 * i + 2;
        }

        for (int i = 0; i < n / 2; i++) {
            ans[2 * i + 1] = 2 * i + 1;
        }

        for (auto x : ans) cout << x << " ";
        cout << "\n";
    }
}