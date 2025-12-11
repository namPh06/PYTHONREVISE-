#include <bits/stdc++.h> 
using namespace std;
long long cnt (long long n){
	return n*(n-1) / 2;
}
int main(){
	ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    int t;
    cin >> t;
    while (t--){
    int n;
	cin >> n;
	long long a[n];
	for (int i = 0 ; i < n  ;i++){
		cin >> a[i];
	}
	map < long long ,long long > mp;
	for (int i = 0 ; i < n ; i++){
		mp[a[i]]++;
	}
	// for (int i = 0 ; i < n ; i++){
	// 	cout << mp[a[i]] <<" ";
	// }
	// cout << "\n";
	long long sum = 0;
	for (int i = 0 ; i < n ; i++){
		if (mp[a[i]] >= 2){
			sum += cnt (mp[a[i]]);
			mp[a[i]] = 0;
		} 
	}
	cout << sum << "\n";
    }
    return 0;
v}
