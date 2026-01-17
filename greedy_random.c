#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#include <math.h>

void shuffle(int *arr, int n) {
	for (int i = n - 1; i > 0; i--) {
		int j = rand() % (i + 1);
		int tmp = arr[i];
		arr[i] = arr[j];
		arr[j] = tmp;
	}
}

int main(int argc, char *argv[]) {
	if (argc != 2) {
		fprintf(stderr, "Usage: %s <input_file>\n", argv[0]);
		return 1;
	}
	
	FILE *f = fopen(argv[1], "r");
	if (!f) return 1;
	
	int n, target;
	fscanf(f, "%d %d", &n, &target);
	
	int *v = malloc(n * sizeof(int));
	for (int i = 0; i < n; i++) {
		fscanf(f, "%d", &v[i]);
	}
	fclose(f);
	
	srand(time(NULL));
	
	clock_t start = clock();
	
	int *tmp = malloc(n * sizeof(int));
	int best_sum = 0;
	int min_err = abs(target);
	int iterations = 1000;
	
	for (int k = 0; k < iterations; k++) {
		// Copy and shuffle
		for (int i = 0; i < n; i++) tmp[i] = v[i];
		shuffle(tmp, n);
		
		int sum = 0;
		for (int i = 0; i < n; i++) {
			if (abs(target - (sum + tmp[i])) < abs(target - sum)) {
				sum += tmp[i];
			}
		}
		
		int err = abs(target - sum);
		if (err < min_err) {
			min_err = err;
			best_sum = sum;
		}
		
		if (min_err == 0) break;
	}
	
	clock_t end = clock();
	double time_ms = (double)(end - start) / CLOCKS_PER_SEC * 1000;
	
	double error = fabs((double)(target - best_sum)) / (fabs(target) + 1e-9);
	
	printf("greedy_random,%d,%d,%.2f,%d,%.6f\n", n, target, time_ms, best_sum, error);
	
	free(v);
	free(tmp);
	
	return 0;
}