#include <bits/stdc++.h>

using namespace std;

int main() {
    int _;
    cin >> _;

    // 1, 2, 3 works
    // 6, 12, 18

    // 1 and 1, 2, 3
    // sum is x + 6y

    while (_--) {
        int n;
        cin >> n;

        if (n == 1) {
            cout << 1 << "\n";
        } else if (n == 2) {
            cout << -1 << "\n";
        } else {
            long long sum = 6;
            cout << "1 2 3 ";
            for (int i = 3; i < n; i++) {
                cout << sum << " ";
                sum *= 2;
            }
            cout << "\n";
        }
    }
}