#include <stdlib.h>

typedef struct {
    int n;
    int discount;
    int customer_count;
    int price_map[201];
} Cashier;

Cashier* cashierCreate(int n, int discount, int* products, int productsSize, int* prices, int pricesSize) {
    Cashier* obj = (Cashier*)malloc(sizeof(Cashier));
    if (!obj) return NULL;

    obj->n = n;
    obj->discount = discount;
    obj->customer_count = 0;

    for (int i = 0; i < productsSize; ++i) {
        obj->price_map[products[i]] = prices[i];
    }
    return obj;
}

double cashierGetBill(Cashier* obj, int* product, int productSize, int* amount, int amountSize) {
    long long subtotal = 0;
    for (int i = 0; i < productSize; ++i) {
        subtotal += (long long)obj->price_map[product[i]] * amount[i];
    }

    obj->customer_count += 1;
    double bill = (double)subtotal;
    if (obj->customer_count % obj->n == 0) {
        bill = bill * (100 - obj->discount) / 100.0;
    }
    return bill;
}

void cashierFree(Cashier* obj) {
    free(obj);
}