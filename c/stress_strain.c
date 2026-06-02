#include <stdio.h>

int main(void) {
    const double force_newtons = 50000.0;
    const double area_m2 = 0.0025;
    const double original_length_m = 1.0;
    const double change_length_m = 0.0012;

    double stress_pa = force_newtons / area_m2;
    double strain = change_length_m / original_length_m;
    double modulus_pa = stress_pa / strain;

    printf("stress_pa,%.3f\n", stress_pa);
    printf("strain,%.6f\n", strain);
    printf("elastic_modulus_gpa,%.3f\n", modulus_pa / 1.0e9);

    return 0;
}
