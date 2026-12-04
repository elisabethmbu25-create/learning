#include <iostream>
using namespace std;

int main() {
    string name = "Elisabeth";
    int hours = 8;
    double rate = 14.25;

    cout << "Hello, I'm " << name << endl;
    cout << "I'm learning C++" << endl;
    cout << hours << " hours at £" << rate << " = £" << hours * rate << endl;

    return 0;
}