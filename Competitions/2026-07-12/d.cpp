#include<bits/stdc++.h>

using namespace std;

int check(long n) {
    long acount = 0;
    long bcount = 0;
    
    int m = n;
    while (n > 0) {
        if (n % 2 == 0) n /= 2;
        else n--;
        acount++;
    }

    long pow = 1;
    while (pow < m) {
        pow *= 2;
        bcount++;
    }

    // return acount < pow - m + bcount;
    return min(acount, pow - m + bcount + 1);
}

int main() {
    int _;
    cin >> _;

    while (_--) {
        int n;
        cin >> n;

        vector<int> a(n);
        for (auto& x : a) cin >> x;

        int odd_count = 0;
        for (auto x : a) if (x % 2) odd_count++;

        long rtn = 0;
        if (odd_count == 0) {
            rtn++;
            for (auto& x : a) x /= 2;
        } else if (odd_count == 1) {
            rtn += 2;
            for (auto& x : a) x = (x + 1) / 2;
        }

        for (auto x : a) rtn += check(x);

        cout << rtn << "\n";
    }
}