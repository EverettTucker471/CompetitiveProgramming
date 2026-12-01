#include <bits/stdc++.h>

using namespace std;

bool match(vector<int>& a, vector<int>& b) {
    sort(a.begin(), a.end());
    sort(b.begin(), b.end());

    for (int i = 0; i < 3; i++) {
        if (a[i] != b[i]) return false;
    }

    return true;
}

bool likes(vector<int>& x, vector<int>& a, vector<int>& b) {
    return match(x, a) || match(x, b);
}

bool checkSplit(vector<vector<int>>& arr, int j) {
    int i = (j + 2) % 3;
    int k = (j + 1) % 3;
    int angle = arr[0][j];  // The angle to split

    for (int sub_ang = 0; sub_ang <= angle; sub_ang += 5) {
        vector<int> t1 = {sub_ang, arr[0][i], 180 - sub_ang - arr[0][i]};
        vector<int> t2 = {angle - sub_ang, arr[0][k], 180 - arr[0][k] - (angle - sub_ang)};

        if (likes(t1, arr[1], arr[2]) && likes(t2, arr[1], arr[2])) {
            return true;
        }
    }

    return false;
}

int main() {
    int _;
    cin >> _;

    while (_--) {
        vector<vector<int>> arr(3, vector<int>(3));
        for (auto& x : arr) {
            for (auto& y : x) {
                cin >> y;
            }
        }

        bool rtn = false;
        for (int i = 0; i < 3; i++) {
            if (checkSplit(arr, i)) {
                rtn = true;
                break;
            }
        }

        cout << (rtn ? "YES" : "NO") << '\n';
    }
}