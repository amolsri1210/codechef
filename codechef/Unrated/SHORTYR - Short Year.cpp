#include <iostream>
#include <string>
using namespace std;

int main() {
    int Y;
    cin >> Y;
    
    int c = 0;
    string sy = "";
    
    while (Y > 0) {
        int x = Y % 10;          // 1. Use 'int' instead of 'xy'
        sy = to_string(x) + sy;  // 2. Add the digit to the front of the string
        Y = Y / 10;
        c++;                     // 3. Increment the counter 'c'
        
        if (c == 2) {
            break;
        }
    }
    
    cout << sy;
    return 0;
}
