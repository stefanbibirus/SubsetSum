#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#include <string.h>
#include <stdbool.h>
#include <math.h>

#define MAX_SUM 2000001
#define OFFSET 1000000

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
	int sum_range = 0;
	for (int i = 0; i < n; i++) {
		fscanf(f, "%d", &v[i]);
		sum_range += abs(v[i]);
	}
	fclose(f);
	
	// Check if DP is feasible
	if (sum_range > 1000000) {
		printf("dp_bitset,%d,%d,0.00,%d,1.000000\n", n, target, 0);
		free(v);
		return 0;
	}
	
	clock_t start = clock();
	
	bool *dp = calloc(MAX_SUM, sizeof(bool));
	dp[OFFSET] = true;
	
	for (int i = 0; i < n; i++) {
		bool *new_dp = malloc(MAX_SUM * sizeof(bool));
		memcpy(new_dp, dp, MAX_SUM * sizeof(bool));
		
		for (int s = 0; s < MAX_SUM; s++) {
			if (dp[s]) {
				int ns = s + v[i];
				if (ns >= 0 && ns < MAX_SUM) {
					new_dp[ns] = true;
				}
			}
		}
		
		free(dp);
		dp = new_dp;
	}
	
	// Find closest sum to target
	int best_sum = OFFSET;
	int min_diff = abs(target);
	
	for (int s = 0; s < MAX_SUM; s++) {
		if (dp[s]) {
			int actual = s - OFFSET;
			int diff = abs(target - actual);
			if (diff < min_diff) {
				min_diff = diff;
				best_sum = actual;
			}
		}
	}
	
	clock_t end = clock();
	double time_ms = (double)(end - start) / CLOCKS_PER_SEC * 1000;
	
	double error = fabs((double)(target - best_sum)) / (fabs(target) + 1e-9);
	
	printf("dp_bitset,%d,%d,%.2f,%d,%.6f\n", n, target, time_ms, best_sum, error);
	
	free(dp);
	free(v);
	
	return 0;
}
