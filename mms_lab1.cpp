#include <iostream>
#include <random>
#include <vector>
#include <clocale>
#include <algorithm>

int main() {
    setlocale(LC_ALL, "Russian");
//    double p = 0.5;
    int amount = 1000;
//    std::cin >> p;
    std::vector<std::vector<bool>> result(amount);

    // eagle 1 reshka 0
    std::random_device rd;
    std::mt19937 gen(rd());
    std::uniform_real_distribution<> dis(0.0, 1.0);

    for (double p = 0.05; p < 1; p += 0.05) {

        for (int j = 0; j < amount; j++) {
            result[j].clear();
        }

        for (int j = 0; j < amount; j++) {
            for (int i = 0; i < 100; i++) {
                if (dis(gen) < p) {
                    result[j].push_back(true);
                }
                else {
                    result[j].push_back(false);
                }
            }
        }

        double count1 = 0;

        for (int j = 0; j < amount; j++) {
            double ones = 0;
            for (int i = 0; i < 100; i++) {
                if (result[j][i] == true) {
                    ones++;
                }
            }
            count1 += (ones / amount);
        }

        std::cout << "В среднем орлов выпало " << count1 << " раз" << '\n';

        int count2 = 0;

        for (int j = 0; j < amount; j++) {
            int ones = 0;
            for (int i = 0; i < 100; i++) {
                if (result[j][i] == true) {
                    ones++;
                }
            }
            if (ones > 60) {
                count2++;
            }
        }

        std::cout << "Больше 60 орлов выпало " << count2 << " раз" << '\n';

        for (int k = 0; k < 10; k++) {
            double avrg = 0;
            for (int j = 0; j < amount; j++) {
                double ones = 0;
                for (int i = k * 10; i < (k + 1) * 10; i++) {
                    if (result[j][i] == true) {
                        ones++;
                    }
                }
                avrg += ones / amount;
            }
            std::cout << "На отрезне от " << k * 10 << " до " << (k + 1) * 10 << " в среднем выпало " << avrg << " орлов" << '\n';
        }

        double pr = 0;
        int lenth = 0;
        int lol = 0;

        for (int lenth = 0; lenth < 50; lenth++) {
            for (int j = 0; j < amount; j++) {
                double ones = 0;
                for (int k = lenth; k < 100 - lenth; k++) {
                    if (result[j][k] == true) {
                        ones++;
                    }
                }
                pr = pr + (ones / (100 - 2 * lenth) / amount);
            }

            lol = lenth;
            if (pr < 0.95) {
                pr = 0;
            }
            else {
                break;
            }
        }

        std::cout << "Вероятность выпадения 0.95 орлов встречается на отрезке от " << lol << " до " << 100 - lol << '\n';

        int prob = 0;

        for (int j = 0; j < amount; j++) {
            bool f = true;
            for (int i = 0; i < 95; i++) {
                if (f && result[j][i] && result[j][i + 1] && result[j][i + 2] && result[j][i + 3] && result[j][i + 4]) {
                    prob++;
                    f = false;
                }
            }
        }

        std::cout << "Серия из 5 орлов подряд встречается с вероятностью " << (double)prob / amount << '\n';
        
        int total_max = 0;
        int max_length = 0;
        int local_max = 0;

        for (int j = 0; j < amount; j++) {
            result[j].push_back(false);
        }

        for (int j = 0; j < amount; j++) {
            for (int i = 0; i < 100; i++) {
                if (result[j][i] && result[j][i + 1]) {
                    local_max++;
                }
                else if (result[j][i] && (!result[j][i + 1])) {
                    local_max++;
                    max_length = std::max(max_length, local_max);
                    local_max = 0;
                }
            }
            total_max += max_length;
            max_length = 0;
        }

        std::cout << "Средняя максимальная длина серии из орлов равна " << (double)total_max / amount << '\n';
}
    return 0;
}
