#!/bin/bash

echo "================================================================================"
echo "SUBSET SUM - COMPREHENSIVE TEST SUITE"
echo "================================================================================"

# Compilează
echo "🔨 Compiling algorithms..."
mkdir -p bin results
gcc -O3 -o bin/backtracking backtracking.c -lm
gcc -O3 -o bin/dp_bitset dp_bitset.c -lm
gcc -O3 -o bin/greedy_random greedy_random.c -lm

if [ $? -ne 0 ]; then
    echo "❌ Compilation failed!"
    exit 1
fi

echo "✅ Compilation successful!"
echo ""

# Header CSV
echo "algorithm,n,target,time_ms,sum_achieved,error_ratio,test_id,category" > results/measurements.csv

# ============================================================================
# TINY TESTS - TOATE ALGORITMII
# ============================================================================
echo "================================================================================"
echo "📊 RUNNING TINY TESTS (N=15-20) - All 3 Algorithms"
echo "================================================================================"

for test in tests/tiny/test*.txt; do
    # SKIP fișierele _meta.txt
    [[ "$test" == *"_meta.txt" ]] && continue
    [ -e "$test" ] || continue
    
    test_name=$(basename "$test" .txt)
    echo "Testing: $test_name"
    
    timeout 60s ./bin/backtracking "$test" >> results/measurements.csv 2>/dev/null && \
        echo "  ✅ Backtracking: OK" || echo "  ⏱️  Backtracking: TIMEOUT/ERROR"
    
    timeout 60s ./bin/dp_bitset "$test" >> results/measurements.csv 2>/dev/null && \
        echo "  ✅ DP: OK" || echo "  ⏱️  DP: TIMEOUT/ERROR"
    
    timeout 60s ./bin/greedy_random "$test" >> results/measurements.csv 2>/dev/null && \
        echo "  ✅ Greedy: OK" || echo "  ⏱️  Greedy: TIMEOUT/ERROR"
    
    echo ""
done

# ============================================================================
# SMALL TESTS - DP + GREEDY
# ============================================================================
echo "================================================================================"
echo "📊 RUNNING SMALL TESTS (N=21-30) - DP & Greedy"
echo "================================================================================"

for test in tests/small/test*.txt; do
    [[ "$test" == *"_meta.txt" ]] && continue
    [ -e "$test" ] || continue
    
    test_name=$(basename "$test" .txt)
    echo "Testing: $test_name"
    
    timeout 60s ./bin/dp_bitset "$test" >> results/measurements.csv 2>/dev/null && \
        echo "  ✅ DP: OK" || echo "  ⏱️  DP: TIMEOUT/ERROR"
    
    timeout 60s ./bin/greedy_random "$test" >> results/measurements.csv 2>/dev/null && \
        echo "  ✅ Greedy: OK" || echo "  ⏱️  Greedy: TIMEOUT/ERROR"
    
    echo ""
done

# ============================================================================
# MEDIUM TESTS - DP + GREEDY
# ============================================================================
echo "================================================================================"
echo "📊 RUNNING MEDIUM TESTS (N=31-100) - DP & Greedy"
echo "================================================================================"

for test in tests/medium/test*.txt; do
    [[ "$test" == *"_meta.txt" ]] && continue
    [ -e "$test" ] || continue
    
    test_name=$(basename "$test" .txt)
    echo "Testing: $test_name"
    
    timeout 60s ./bin/dp_bitset "$test" >> results/measurements.csv 2>/dev/null && \
        echo "  ✅ DP: OK" || echo "  ⏱️  DP: TIMEOUT/ERROR"
    
    timeout 60s ./bin/greedy_random "$test" >> results/measurements.csv 2>/dev/null && \
        echo "  ✅ Greedy: OK" || echo "  ⏱️  Greedy: TIMEOUT/ERROR"
    
    echo ""
done

# ============================================================================
# LARGE TESTS - DOAR GREEDY
# ============================================================================
echo "================================================================================"
echo "📊 RUNNING LARGE TESTS (N>100) - Greedy Only"
echo "================================================================================"

for test in tests/large/test*.txt; do
    [[ "$test" == *"_meta.txt" ]] && continue
    [ -e "$test" ] || continue
    
    test_name=$(basename "$test" .txt)
    echo "Testing: $test_name"
    
    timeout 60s ./bin/greedy_random "$test" >> results/measurements.csv 2>/dev/null && \
        echo "  ✅ Greedy: OK" || echo "  ⏱️  Greedy: TIMEOUT/ERROR"
    
    echo ""
done

# ============================================================================
# REZUMAT
# ============================================================================
echo "================================================================================"
echo "✅ TEST EXECUTION COMPLETE"
echo "================================================================================"

# Numără liniile din CSV (minus header)
total_results=$(($(wc -l < results/measurements.csv) - 1))
echo "📊 Total measurements recorded: $total_results"
echo "📁 Results saved to: results/measurements.csv"
echo ""

# Verifică dacă există erori
if [ $total_results -eq 0 ]; then
    echo "⚠️  WARNING: No results recorded! Check for compilation/runtime errors."
else
    echo "Next step: Run 'python3 visualize.py' to generate graphs and tables"
fi
echo "================================================================================"