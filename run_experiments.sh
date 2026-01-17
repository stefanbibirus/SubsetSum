#!/bin/bash

# Compilează
echo "Compiling..."
mkdir -p bin results
gcc -O3 -o bin/backtracking backtracking.c -lm
gcc -O3 -o bin/dp_bitset dp_bitset.c -lm
gcc -O3 -o bin/greedy_random greedy_random.c -lm

# Header CSV
echo "algorithm,n,target,time_ms,sum_achieved,error_ratio" > results/measurements.csv

# Small tests
echo "Running small tests..."
for test in tests/small/*.txt; do
    timeout 60s ./bin/backtracking "$test" >> results/measurements.csv 2>/dev/null
    timeout 60s ./bin/dp_bitset "$test" >> results/measurements.csv 2>/dev/null
    timeout 60s ./bin/greedy_random "$test" >> results/measurements.csv 2>/dev/null
done

# Medium tests
echo "Running medium tests..."
for test in tests/medium/*.txt; do
    timeout 60s ./bin/dp_bitset "$test" >> results/measurements.csv 2>/dev/null
    timeout 60s ./bin/greedy_random "$test" >> results/measurements.csv 2>/dev/null
done

# Large tests
echo "Running large tests..."
for test in tests/large/*.txt; do
    timeout 60s ./bin/greedy_random "$test" >> results/measurements.csv 2>/dev/null
done

echo "Done! Check results/measurements.csv"