/* 
 * Example file for C-REPL
 * 
 * Copyright (C) 2025 Jacco van der Have
 * Licensed under the GNU Free Documentation License 1.3
 * Full text in COPYING.FDL
 * NO WARRANTY, use at your own risk
 */
#include <stdio.h>
#include <math.h>

int main() {
    double x = 9.0;
    double y = sqrt(x);      // square root
    double z = pow(x, 2);    // x squared

    printf("x = %.2f\n", x);
    printf("sqrt(x) = %.2f\n", y);
    printf("x^2 = %.2f\n", z);

    // additional math functions
    double angle = 3.14159 / 4; // 45 degrees
    printf("sin(45°) = %.2f\n", sin(angle));
    printf("cos(45°) = %.2f\n", cos(angle));
    printf("tan(45°) = %.2f\n", tan(angle));

    return 0;
}
