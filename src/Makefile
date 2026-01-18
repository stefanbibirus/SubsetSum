CC=gcc
CFLAGS=-O3 -Wall
TESTS=tests
SRC=src

BT=backtracking
DP=dp_bitset
GR=greedy

CSV=measurements.csv

.PHONY: all clean run test_tiny test_small test_medium test_large

all: $(BT) $(DP) $(GR)

$(BT): $(SRC)/backtracking.c
	$(CC) $(CFLAGS) -o $@ $< -lm

$(DP): $(SRC)/dp_bitset.c
	$(CC) $(CFLAGS) -o $@ $< -lm

$(GR): $(SRC)/greedy_random.c
	$(CC) $(CFLAGS) -o $@ $< -lm

run: all
	echo "algorithm,n,target,time_ms,sum_achieved,error_ratio,test_id,category" > $(CSV)
	$(MAKE) test_tiny
	$(MAKE) test_small
	$(MAKE) test_medium
	$(MAKE) test_large

test_tiny:
	@for f in $(TESTS)/tiny/test*.txt; do \
		echo "TINY: $$f"; \
		timeout 60s ./$(BT) $$f >> $(CSV) || true; \
		timeout 60s ./$(DP) $$f >> $(CSV) || true; \
		timeout 60s ./$(GR) $$f >> $(CSV) || true; \
	done

test_small:
	@for f in $(TESTS)/small/test*.txt; do \
		echo "SMALL: $$f"; \
		timeout 60s ./$(DP) $$f >> $(CSV) || true; \
		timeout 60s ./$(GR) $$f >> $(CSV) || true; \
	done

test_medium:
	@for f in $(TESTS)/medium/test*.txt; do \
		echo "MEDIUM: $$f"; \
		timeout 60s ./$(DP) $$f >> $(CSV) || true; \
		timeout 60s ./$(GR) $$f >> $(CSV) || true; \
	done

test_large:
	@for f in $(TESTS)/large/test*.txt; do \
		echo "LARGE: $$f"; \
		timeout 60s ./$(GR) $$f >> $(CSV) || true; \
	done

clean:
	rm -f $(BT) $(DP) $(GR) $(CSV)
