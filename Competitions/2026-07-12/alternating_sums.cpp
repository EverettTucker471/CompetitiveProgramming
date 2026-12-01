#include <bits/stdc++.h>

using namespace std;

long MOD = 1000000007;

// We get MLE, so use alternating condition to prune maps

int main() {
    int _;
    cin >> _;

    while (_--) {
        int n;
        cin >> n;

        vector<int> a(n);
        for (auto& x : a) cin >> x;

        // Sum, # of combinations to get there
        // dp[][0] stores odd length sequences
        // dp[][1] stores even length sequences
        vector<vector<map<long, long>>> dp(n + 1, vector<map<long, long>>(2));

        dp[0][1][0] = 0;
        dp[0][0][0] = 1;
        for (int i = 1; i <= n; i++) {
            // If we don't take it
            for (auto x : dp[i - 1][0]) {
                if (!(a[i - 1] > 0 && x.first < 0 && x.first > -a[i - 1])) dp[i][0][x.first] = x.second;
                // dp[i][0][x.first] = x.second;
                // if (x.first == 0 || x.first >= abs(a[i - 1]) || x.first <= -abs(a[i - 1])) dp[i][0][x.first] = x.second;
            }
            for (auto x : dp[i - 1][1]) {
                if (!(a[i - 1] > 0 && x.first > 0 && x.first < a[i - 1])) dp[i][1][x.first] = x.second;
                // if (x.first == 0 || x.first >= abs(a[i - 1]) || x.first <= -abs(a[i - 1])) dp[i][1][x.first] = x.second;
            }

            // If we do take it
            for (auto x : dp[i - 1][0]) {
                dp[i][1][x.first + a[i - 1]] = (dp[i][1][x.first + a[i - 1]] + x.second) % MOD;
            }
            for (auto x : dp[i - 1][1]) {
                dp[i][0][x.first - a[i - 1]] = (dp[i][0][x.first - a[i - 1]] + x.second) % MOD;
            }
        }

        cout << dp[n][0][0] + dp[n][1][0] << "\n";
    }
}