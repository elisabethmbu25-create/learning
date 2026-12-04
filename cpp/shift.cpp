#include <iostream>
using namespace std;

class Shift {
public:
    string worker;
    int hours;
    double rate;
    string place;

    double calculatePay() {
        return hours * rate;
    }

    void show() {
        cout << worker << " worked " << hours << " hours at " << place << endl;
        cout << "Pay = £" << calculatePay() << endl;
    }
};

int main() {
    Shift shift1;
    shift1.worker = "Elisabeth";
    shift1.hours = 8;
    shift1.rate = 14.25;
    shift1.place = "Florence";

    Shift shift2;
    shift2.worker = "Elisabeth";
    shift2.hours = 12;
    shift2.rate = 14.25;
    shift2.place = "Cavalry";

    shift1.show();
    shift2.show();

    return 0;
}