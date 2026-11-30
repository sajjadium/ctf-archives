/*
 * Lemonade Stand Inventory System (build 0.9.3-legacy)
 *
 * Old intern project for tracking stand inventory from a terminal.
 * Nobody's touched this in years -- it just works, so it stays.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>

#define N 10

struct blob_t {
    int a;
    int b[N];
};

struct blob_t g;

static void setup(void) {
    g.a = 0;
    for (int i = 0; i < N; i++) {
        g.b[i] = (i + 1) * 10;
    }
}

static void reveal(void) {
    FILE *fp = fopen("flag.txt", "r");
    if (!fp) {
        printf("[!] flag.txt is missing -- ask an admin to configure this box.\n");
        return;
    }
    char tmp[256];
    if (fgets(tmp, sizeof(tmp), fp)) {
        printf("%s", tmp);
        if (tmp[strlen(tmp) - 1] != '\n') printf("\n");
    }
    fclose(fp);
}

static void banner(void) {
    printf("\n=== Lemonade Stand Inventory ===\n");
    printf("1) Check stock level\n");
    printf("2) Set stock level\n");
    printf("3) Admin panel\n");
    printf("4) Exit\n");
    printf("> ");
}

static int rd(long *p) {
    if (scanf("%ld", p) != 1) return 0;
    return 1;
}

static int chk(long v) {
    return v < N;
}

int main(void) {
    setvbuf(stdout, NULL, _IONBF, 0);
    setvbuf(stdin, NULL, _IONBF, 0);

    setup();

    long op;
    while (1) {
        banner();
        if (!rd(&op)) break;

        switch (op) {
        case 1: {
            long k;
            printf("Index: ");
            if (!rd(&k)) goto done;
            if (!chk(k)) { printf("Out of range.\n"); continue; }
            printf("stock[%ld] = %d\n", k, g.b[k]);
            break;
        }
        case 2: {
            long k, v;
            printf("Index: ");
            if (!rd(&k)) goto done;
            if (!chk(k)) { printf("Out of range.\n"); continue; }
            printf("New value: ");
            if (!rd(&v)) goto done;
            g.b[k] = (int)v;
            printf("Updated.\n");
            break;
        }
        case 3:
            if (g.a) {
                printf("Welcome, admin!\n");
                reveal();
            } else {
                printf("Access denied: admin flag not set.\n");
            }
            break;
        case 4:
            printf("Bye!\n");
            goto done;
        default:
            printf("Invalid choice.\n");
        }
    }
done:
    return 0;
}
