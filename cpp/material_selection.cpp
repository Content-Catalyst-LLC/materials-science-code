#include <algorithm>
#include <iostream>
#include <string>
#include <vector>

struct Material {
    std::string name;
    double density;
    double yield_strength;
    double embodied_carbon;
};

int main() {
    std::vector<Material> materials = {
        {"Structural Steel", 7850.0, 350.0, 1.9},
        {"Recycled Aluminum Alloy", 2700.0, 240.0, 3.5},
        {"Titanium Alloy Ti-6Al-4V", 4430.0, 880.0, 35.0}
    };

    std::sort(materials.begin(), materials.end(), [](const Material& a, const Material& b) {
        return (a.yield_strength / a.density) > (b.yield_strength / b.density);
    });

    std::cout << "material,strength_to_weight\n";
    for (const auto& m : materials) {
        std::cout << m.name << "," << (m.yield_strength / m.density) << "\n";
    }

    return 0;
}
