#include <bits/stdc++.h>

using namespace std;

int main() {
    int n;
    cin >> n;
    string s;
    cin >> s;

    int rtn = 0;
    for (int i = 0; i < n; i++) {
        bool left = (i == 0 || s[i - 1] != '2');
        bool right = (i == n - 2 || s[i + 1] != '2');
        if (s[i] == '1' && left && right) {
            s[i] = '2';
            rtn++;
        }
    }

    cout << rtn << '\n';
}