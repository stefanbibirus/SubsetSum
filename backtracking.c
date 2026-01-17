#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#include <string.h>
#include <math.h>

typedef struct {
	int *best_indices;
	int best_count;
	int best_sum;
	int best_diff;
} State;

void backtrack(int *v, int n, int target, int idx, int sum, int *curr, int cnt, State *state) {
	int diff = abs(target - sum);
	
	if (diff < state->best_diff) {
		state->best_diff = diff;
		state->best_sum = sum;
		state->best_count = cnt;
		memcpy(state->best_indices, curr, cnt * sizeof(int));
	}
	
	if (idx == n || sum == target) return;
	
	// Include
	curr[cnt] = idx;
	backtrack(v, n, target, idx + 1, sum + v[idx], curr, cnt + 1, state);
	
	// Exclude
	backtrack(v, n, target, idx + 1, sum, curr, cnt, state);
}

int main(int argc, char *argv[]) {
	if (argc != 2) {
		fprintf(stderr, "Usage: %s <input_file>\n", argv[0]);
		return 1;
	}
	
	FILE *f = fopen(argv[1], "r");
	if (!f) {
		fprintf(stderr, "Cannot open file\n");
		return 1;
	}
	
	int n, target;
	fscanf(f, "%d %d", &n, &target);
	
	int *v = malloc(n * sizeof(int));
	for (int i = 0; i < n; i++) {
		fscanf(f, "%d", &v[i]);
	}
	fclose(f);
	
	clock_t start = clock();
	
	State state;
	state.best_indices = malloc(n * sizeof(int));
	state.best_count = 0;
	state.best_sum = 0;
	state.best_diff = abs(target);
	
	int *curr = malloc(n * sizeof(int));
	backtrack(v, n, target, 0, 0, curr, 0, &state);
	
	clock_t end = clock();
	double time_ms = (double)(end - start) / CLOCKS_PER_SEC * 1000;
	
	double error = fabs((double)(target - state.best_sum)) / (fabs(target) + 1e-9);
	
	printf("backtracking,%d,%d,%.2f,%d,%.6f\n", n, target, time_ms, state.best_sum, error);
	
	free(v);
	free(curr);
	free(state.best_indices);
	
	return 0;
}