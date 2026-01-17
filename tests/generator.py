import random
import os

def generate_test(n, max_val, target_type, filename):
    """
    Generează un test pentru Subset Sum
    
    n: număr elemente
    max_val: valoarea maximă
    target_type: 'exact', 'close', 'hard', 'impossible'
    """
    # Generează valorile
    values = []
    for _ in range(n):
        if random.random() < 0.7:  # 70% pozitive
            values.append(random.randint(1, max_val))
        else:  # 30% negative
            values.append(random.randint(-max_val // 2, -1))
    
    # Generează target în funcție de tip
    if target_type == 'exact':
        # Target = suma unei submulțimi aleatorii (garantat soluție)
        subset_size = random.randint(n // 4, n // 2)
        indices = random.sample(range(n), subset_size)
        target = sum(values[i] for i in indices)
    
    elif target_type == 'close':
        # Target foarte aproape de o sumă posibilă
        total_positive = sum(v for v in values if v > 0)
        target = total_positive // 2 + random.randint(-100, 100)
    
    elif target_type == 'hard':
        # Target aleator în range-ul sumelor
        total_sum = sum(abs(v) for v in values)
        target = random.randint(-total_sum // 2, total_sum // 2)
    
    else:  # impossible
        # Target mult în afara range-ului
        total_sum = sum(abs(v) for v in values)
        target = total_sum + random.randint(10000, 100000)
    
    # Scrie testul
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    with open(filename, 'w') as f:
        f.write(f"{n} {target}\n")
        for v in values:
            f.write(f"{v}\n")
    
    print(f"Generated: {filename} (n={n}, target={target}, type={target_type})")

# Creează directoare
os.makedirs("tests/small", exist_ok=True)
os.makedirs("tests/medium", exist_ok=True)
os.makedirs("tests/large", exist_ok=True)

# SMALL tests (n=15-22, pentru backtracking)
print("=== Generating SMALL tests ===")
for i in range(5):
    n = 15 + i
    generate_test(n, 1000, 'exact', f"tests/small/test_{i:02d}_exact.txt")
    generate_test(n, 1000, 'close', f"tests/small/test_{i:02d}_close.txt")
    generate_test(n, 1000, 'hard', f"tests/small/test_{i:02d}_hard.txt")

# MEDIUM tests (n=25-35, pentru DP)
print("\n=== Generating MEDIUM tests ===")
for i in range(5):
    n = 25 + i * 2
    generate_test(n, 10000, 'exact', f"tests/medium/test_{i:02d}_exact.txt")
    generate_test(n, 10000, 'close', f"tests/medium/test_{i:02d}_close.txt")
    generate_test(n, 10000, 'hard', f"tests/medium/test_{i:02d}_hard.txt")

# LARGE tests (n=100-10000, doar pentru greedy)
print("\n=== Generating LARGE tests ===")
test_sizes = [100, 500, 1000, 5000, 10000]
for i, n in enumerate(test_sizes):
    generate_test(n, 100000, 'close', f"tests/large/test_{i:02d}_n{n}.txt")

print("\n✅ Test generation complete!")