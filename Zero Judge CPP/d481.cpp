#include <bits/stdc++.h>

using namespace std;

int main(){
    cin.sync_with_stdio(0);
    cin.tie(0);

    long long int r,c,r2,c2;

    while(cin >> r >> c >> r2 >> c2){
        
        if(c!=r2){
            cout << "Error\n";
            continue;
        }

        long long int arr[r][c];
        for(int i=0;i<r;i++){
            for(int j=0;j<c;j++){
                cin >> arr[i][j];
            }
        }
    
        long long int arr2[r2][c2];
        for(int i=0;i<r2;i++){
            for(int j=0;j<c2;j++){
                cin >> arr2[i][j];
            }
        }

        if(c!=r2){
            cout << "Error\n";
            continue;
        }

        //all = 0
        long long int ans[r][c2];
        for(int i=0;i<r;i++){
            for(int j=0;j<c2;j++){
                ans[i][j]=0;
            }
        }

        for(int i=0;i<r;i++){
            for(int j=0;j<c2;j++){
                
                for(int k=0;k<c;k++){
                    ans[i][j] += arr[i][k]*arr2[k][j];
                    //00+00 01+10 02+20
                    //00+01 01+11 02+21
                    //10+00 11+10 12+20
                    //10+01 11+11 12+21
                }
            }
        }

        for(int i=0;i<r;i++){
            for(int j=0;j<c2;j++){
                if(j+1==c2){
                    cout << ans[i][j];
                }
                else{
                    cout << ans[i][j] << " ";
                }
            }
            cout << '\n';
        }  
    }
}