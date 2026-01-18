import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import os

# Configurare stilizare
sns.set_style("whitegrid")
plt.rcParams['figure.dpi'] = 300
plt.rcParams['font.size'] = 10
plt.rcParams['axes.labelsize'] = 12
plt.rcParams['axes.titlesize'] = 14
plt.rcParams['legend.fontsize'] = 10

# Creează directorul plots dacă nu există
os.makedirs('plots', exist_ok=True)

# Citește datele
print("📊 Loading data from results/measurements.csv...")
df = pd.read_csv('results/measurements.csv')

# Afișează info despre date
print(f"✅ Loaded {len(df)} measurements")
print(f"Algorithms: {df['algorithm'].unique()}")
print(f"Categories: {df['category'].unique()}")
print(f"Test IDs: {len(df['test_id'].unique())} unique tests")
print(f"N range: {df['n'].min()} - {df['n'].max()}")
print()

# ==============================================================================
# GRAFIC 1A: Backtracking vs DP (Small Tests Only - N ≤ 30)
# ==============================================================================
print("📈 Generating: Backtracking vs DP Comparison (Small Tests)...")
plt.figure(figsize=(12, 7))

small_data = df[(df['n'] <= 30) & (df['time_ms'] > 0)].copy()

for algo in ['backtracking', 'dp_bitset']:
    data = small_data[small_data['algorithm'] == algo].sort_values('n')
    if len(data) > 0:
        plt.plot(data['n'], data['time_ms'], 
                marker='o' if algo == 'backtracking' else 's',
                label=algo.replace('_', ' ').title(),
                linewidth=2.5,
                markersize=8,
                alpha=0.8)

plt.xlabel('Number of elements (N)', fontsize=13, fontweight='bold')
plt.ylabel('Execution Time (ms)', fontsize=13, fontweight='bold')
plt.title('Backtracking vs Dynamic Programming (N ≤ 30)', 
          fontsize=15, fontweight='bold', pad=20)
plt.yscale('log')  # Scala logaritmică pentru a vedea ambii algoritmi
plt.legend(loc='upper left', framealpha=0.9, fontsize=12)
plt.grid(True, alpha=0.3, linestyle='--')
plt.xlim(14, 31)  # Focus pe range-ul relevant

# Adaugă adnotări pentru puncte cheie
backtrack_data = small_data[small_data['algorithm'] == 'backtracking']
if len(backtrack_data) > 0:
    max_point = backtrack_data.loc[backtrack_data['time_ms'].idxmax()]
    plt.annotate(f'Max: {max_point["time_ms"]:.1f}ms\n(N={int(max_point["n"])})',
                xy=(max_point['n'], max_point['time_ms']),
                xytext=(max_point['n']-2, max_point['time_ms']*2),
                arrowprops=dict(arrowstyle='->', color='red', lw=2),
                fontsize=10, color='red', fontweight='bold')

plt.tight_layout()
plt.savefig('plots/time_vs_n_small.png', dpi=300, bbox_inches='tight')
print("   ✅ Saved: plots/time_vs_n_small.png")

# ==============================================================================
# GRAFIC 1B: DP vs Greedy (Medium Tests - N ≤ 100)
# ==============================================================================
print("📈 Generating: DP vs Greedy Comparison (Medium Tests)...")
plt.figure(figsize=(12, 7))

medium_data = df[(df['n'] <= 100) & (df['time_ms'] > 0)].copy()

for algo in ['dp_bitset', 'greedy_random']:
    data = medium_data[medium_data['algorithm'] == algo].sort_values('n')
    if len(data) > 0:
        plt.plot(data['n'], data['time_ms'], 
                marker='s' if algo == 'dp_bitset' else '^',
                label=algo.replace('_', ' ').title(),
                linewidth=2.5,
                markersize=8,
                alpha=0.8)

plt.xlabel('Number of elements (N)', fontsize=13, fontweight='bold')
plt.ylabel('Execution Time (ms)', fontsize=13, fontweight='bold')
plt.title('Dynamic Programming vs Greedy Heuristic (N ≤ 100)', 
          fontsize=15, fontweight='bold', pad=20)
plt.yscale('log')  # Scala logaritmică
plt.legend(loc='upper left', framealpha=0.9, fontsize=12)
plt.grid(True, alpha=0.3, linestyle='--')

# Adaugă linie de separație la N=30
plt.axvline(x=30, color='gray', linestyle=':', linewidth=2, alpha=0.5, label='Small/Medium boundary')

plt.tight_layout()
plt.savefig('plots/time_vs_n_medium.png', dpi=300, bbox_inches='tight')
print("   ✅ Saved: plots/time_vs_n_medium.png")

# ==============================================================================
# GRAFIC 1C: Greedy Scalability (Large Tests - All N)
# ==============================================================================
print("📈 Generating: Greedy Scalability (Large Scale)...")
plt.figure(figsize=(12, 7))

greedy_data = df[(df['algorithm'] == 'greedy_random') & (df['time_ms'] > 0)].sort_values('n')

if len(greedy_data) > 0:
    plt.plot(greedy_data['n'], greedy_data['time_ms'], 
            marker='^', 
            label='Greedy Random',
            linewidth=2.5,
            markersize=8,
            color='#2ca02c',
            alpha=0.8)
    
    # Adaugă linie de trend (polynomial fit)
    z = np.polyfit(greedy_data['n'], greedy_data['time_ms'], 2)
    p = np.poly1d(z)
    x_smooth = np.linspace(greedy_data['n'].min(), greedy_data['n'].max(), 100)
    plt.plot(x_smooth, p(x_smooth), 
            linestyle='--', color='red', linewidth=2, alpha=0.5, label='Trend line')

plt.xlabel('Number of elements (N)', fontsize=13, fontweight='bold')
plt.ylabel('Execution Time (ms)', fontsize=13, fontweight='bold')
plt.title('Greedy Heuristic Scalability (N = 15 to 10,000)', 
          fontsize=15, fontweight='bold', pad=20)
# NU folosim yscale('log') aici ca să vedem creșterea liniară
plt.legend(loc='upper left', framealpha=0.9, fontsize=12)
plt.grid(True, alpha=0.3, linestyle='--')

# Adaugă adnotări pentru N mic și N mare
if len(greedy_data) > 1:
    min_n = greedy_data.iloc[0]
    max_n = greedy_data.iloc[-1]
    plt.annotate(f'N={int(min_n["n"])}\n{min_n["time_ms"]:.2f}ms',
                xy=(min_n['n'], min_n['time_ms']),
                xytext=(min_n['n']+500, min_n['time_ms']+0.5),
                arrowprops=dict(arrowstyle='->', color='blue', lw=2),
                fontsize=10, color='blue', fontweight='bold')
    
    plt.annotate(f'N={int(max_n["n"])}\n{max_n["time_ms"]:.2f}ms',
                xy=(max_n['n'], max_n['time_ms']),
                xytext=(max_n['n']-2000, max_n['time_ms']+0.5),
                arrowprops=dict(arrowstyle='->', color='blue', lw=2),
                fontsize=10, color='blue', fontweight='bold')

plt.tight_layout()
plt.savefig('plots/time_vs_n_large.png', dpi=300, bbox_inches='tight')
print("   ✅ Saved: plots/time_vs_n_large.png")

# ==============================================================================
# GRAFIC 1D (BONUS): Toate pe același grafic DAR cu axe duble
# ==============================================================================
print("📈 Generating: Combined view with dual axes...")
fig, ax1 = plt.subplots(figsize=(14, 8))

# Axa stângă: Backtracking + DP
color1 = '#1f77b4'
ax1.set_xlabel('Number of elements (N)', fontsize=13, fontweight='bold')
ax1.set_ylabel('Time (ms) - Backtracking & DP', fontsize=13, fontweight='bold', color=color1)
ax1.set_yscale('log')
ax1.tick_params(axis='y', labelcolor=color1)

for algo in ['backtracking', 'dp_bitset']:
    data = df[(df['algorithm'] == algo) & (df['time_ms'] > 0)].sort_values('n')
    if len(data) > 0:
        ax1.plot(data['n'], data['time_ms'],
                marker='o' if algo == 'backtracking' else 's',
                label=algo.replace('_', ' ').title(),
                linewidth=2.5, markersize=7, alpha=0.8)

ax1.legend(loc='upper left', fontsize=11)
ax1.grid(True, alpha=0.3, linestyle='--')

# Axa dreaptă: Greedy (scala diferită)
ax2 = ax1.twinx()
color2 = '#2ca02c'
ax2.set_ylabel('Time (ms) - Greedy', fontsize=13, fontweight='bold', color=color2)
ax2.tick_params(axis='y', labelcolor=color2)

greedy_data = df[(df['algorithm'] == 'greedy_random') & (df['time_ms'] > 0)].sort_values('n')
if len(greedy_data) > 0:
    ax2.plot(greedy_data['n'], greedy_data['time_ms'],
            marker='^', label='Greedy Random',
            linewidth=2.5, markersize=7, color=color2, alpha=0.8)
    ax2.legend(loc='upper right', fontsize=11)

plt.title('Algorithm Performance Comparison (Dual Axes)', 
          fontsize=15, fontweight='bold', pad=20)
plt.tight_layout()
plt.savefig('plots/time_vs_n_dual_axes.png', dpi=300, bbox_inches='tight')
print("   ✅ Saved: plots/time_vs_n_dual_axes.png")

# ==============================================================================
# GRAFIC 2: Greedy Heuristic Error Rate (FILTRAT - fără teste impossible)
# ==============================================================================
print("📈 Generating: Greedy Error Rate (Filtered)...")
plt.figure(figsize=(12, 7))

greedy = df[df['algorithm'] == 'greedy_random'].copy()
# Filtrează testele cu eroare > 50% (probabil impossible)
greedy_filtered = greedy[greedy['error_ratio'] < 0.5]

# Scatter plot principal
plt.scatter(greedy_filtered['n'], greedy_filtered['error_ratio'] * 100, 
           alpha=0.6, s=80, color='#ff7f0e', edgecolors='black', linewidth=0.5)

# Adaugă linie de trend (medie mobilă)
if len(greedy_filtered) > 0:
    greedy_grouped = greedy_filtered.groupby('n')['error_ratio'].mean() * 100
    plt.plot(greedy_grouped.index, greedy_grouped.values, 
             color='red', linewidth=3, linestyle='--', label='Average Error', alpha=0.7)

plt.xlabel('Number of elements (N)', fontsize=13, fontweight='bold')
plt.ylabel('Error Rate (%)', fontsize=13, fontweight='bold')
plt.title('Greedy Heuristic Error Rate (Realistic Tests Only)', 
          fontsize=15, fontweight='bold', pad=20)
plt.ylim(-1, max(25, greedy_filtered['error_ratio'].max() * 100 + 2))
plt.legend()
plt.grid(True, alpha=0.3, linestyle='--')
plt.tight_layout()
plt.savefig('plots/greedy_accuracy.png', dpi=300, bbox_inches='tight')
print("   ✅ Saved: plots/greedy_accuracy.png")

# ==============================================================================
# GRAFIC 3: Algorithm Performance Distribution (Boxplot pe teste mici)
# ==============================================================================
print("📈 Generating: Algorithm Performance Distribution...")
plt.figure(figsize=(12, 7))

# Filtrează doar teste mici (N ≤ 22) unde toate algoritmii pot rula
small_tests = df[df['n'] <= 22].copy()
small_tests = small_tests[small_tests['time_ms'] > 0]  # Exclude timeout-urile

# Creează boxplot
box = sns.boxplot(data=small_tests, x='algorithm', y='time_ms', 
                  palette=['#1f77b4', '#ff7f0e', '#2ca02c'])

# Adaugă puncte individuale
sns.stripplot(data=small_tests, x='algorithm', y='time_ms', 
              color='black', alpha=0.3, size=4)

plt.ylabel('Execution Time (ms)', fontsize=13, fontweight='bold')
plt.xlabel('Algorithm', fontsize=13, fontweight='bold')
plt.title('Algorithm Performance Distribution (Small Tests, N ≤ 22)', 
          fontsize=15, fontweight='bold', pad=20)

# Redenumește etichetele axei X
ax = plt.gca()
labels = [item.get_text() for item in ax.get_xticklabels()]
ax.set_xticklabels([l.replace('_', ' ').title() for l in labels], rotation=0)

plt.grid(True, alpha=0.3, axis='y', linestyle='--')
plt.tight_layout()
plt.savefig('plots/boxplot_comparison.png', dpi=300, bbox_inches='tight')
print("   ✅ Saved: plots/boxplot_comparison.png")

# ==============================================================================
# GRAFIC 4: Speedup Factor (DP vs Greedy)
# ==============================================================================
print("📈 Generating: Speedup Factor...")
plt.figure(figsize=(12, 7))

# Calculează speedup-ul
comparison = df[df['algorithm'].isin(['dp_bitset', 'greedy_random'])].copy()
comparison = comparison[comparison['time_ms'] > 0]

pivot = comparison.pivot_table(values='time_ms', index='n', columns='algorithm', aggfunc='mean')

if 'dp_bitset' in pivot.columns and 'greedy_random' in pivot.columns:
    pivot['speedup'] = pivot['dp_bitset'] / pivot['greedy_random']
    
    plt.plot(pivot.index, pivot['speedup'], 
             marker='D', linewidth=3, markersize=8,
             color='purple', label='DP / Greedy')
    
    # Adaugă linie orizontală la y=1 (performanță egală)
    plt.axhline(y=1, color='red', linestyle='--', linewidth=2, alpha=0.5, label='Equal Performance')
    
    plt.xlabel('Number of elements (N)', fontsize=13, fontweight='bold')
    plt.ylabel('Speedup Factor (DP time / Greedy time)', fontsize=13, fontweight='bold')
    plt.title('How Much Faster is Greedy vs Dynamic Programming?', 
              fontsize=15, fontweight='bold', pad=20)
    plt.legend(loc='upper left', framealpha=0.9)
    plt.grid(True, alpha=0.3, linestyle='--')
    plt.tight_layout()
    plt.savefig('plots/speedup.png', dpi=300, bbox_inches='tight')
    print("   ✅ Saved: plots/speedup.png")
else:
    print("   ⚠️  Skipped: Not enough data for speedup calculation")
    plt.close()

# ==============================================================================
# GRAFIC 5: Time-Accuracy Trade-off
# ==============================================================================
print("📈 Generating: Time-Accuracy Trade-off...")
plt.figure(figsize=(12, 7))

for algo in df['algorithm'].unique():
    data = df[(df['algorithm'] == algo) & (df['time_ms'] > 0)].copy()
    
    # Grupează pe n și calculează medie
    grouped = data.groupby('n').agg({
        'time_ms': 'mean',
        'error_ratio': 'mean'
    }).reset_index()
    
    plt.scatter(grouped['time_ms'], grouped['error_ratio'] * 100, 
               s=150, label=algo.replace('_', ' ').title(), 
               alpha=0.7, edgecolors='black', linewidth=0.5)

plt.xlabel('Average Execution Time (ms)', fontsize=13, fontweight='bold')
plt.ylabel('Average Error Rate (%)', fontsize=13, fontweight='bold')
plt.title('Time-Accuracy Trade-off', fontsize=15, fontweight='bold', pad=20)
plt.xscale('log')
plt.legend(loc='upper right', framealpha=0.9)
plt.grid(True, alpha=0.3, linestyle='--')
plt.tight_layout()
plt.savefig('plots/tradeoff.png', dpi=300, bbox_inches='tight')
print("   ✅ Saved: plots/tradeoff.png")

# ==============================================================================
# GRAFIC 6: Heatmap - Performanță pe categorii de mărime și algoritm
# ==============================================================================
print("📈 Generating: Performance Heatmap...")
plt.figure(figsize=(10, 6))

# Categorii de mărime
df['size_category'] = pd.cut(df['n'], 
                              bins=[0, 20, 30, 100, 11000], 
                              labels=['Tiny (≤20)', 'Small (21-30)', 
                                      'Medium (31-100)', 'Large (>100)'])

# Pivot table pentru heatmap
heatmap_data = df[df['time_ms'] > 0].pivot_table(
    values='time_ms',
    index='size_category',
    columns='algorithm',
    aggfunc='mean'
)

# Redenumește coloanele
heatmap_data.columns = [c.replace('_', ' ').title() for c in heatmap_data.columns]

sns.heatmap(heatmap_data, annot=True, fmt='.2f', cmap='YlOrRd', 
            cbar_kws={'label': 'Time (ms)'}, linewidths=0.5)

plt.title('Average Execution Time by Problem Size', fontsize=15, fontweight='bold', pad=20)
plt.ylabel('Problem Size Category', fontsize=12, fontweight='bold')
plt.xlabel('Algorithm', fontsize=12, fontweight='bold')
plt.tight_layout()
plt.savefig('plots/heatmap.png', dpi=300, bbox_inches='tight')
print("   ✅ Saved: plots/heatmap.png")

# ==============================================================================
# TABELE PENTRU RAPORT
# ==============================================================================
print("\n" + "="*80)
print("📊 GENERATING TABLES FOR REPORT")
print("="*80)

# TABEL 1: Statistici generale
print("\n=== TABEL 1: General Statistics ===\n")
summary = df[df['time_ms'] > 0].groupby('algorithm').agg({
    'time_ms': ['mean', 'std', 'min', 'max'],
    'error_ratio': 'mean',
    'n': 'count'
}).round(3)

summary.columns = ['Time Mean (ms)', 'Time Std', 'Time Min (ms)', 'Time Max (ms)', 
                   'Avg Error', 'Test Count']
summary['Avg Error'] = (summary['Avg Error'] * 100).round(2).astype(str) + '%'

print(summary.to_string())
print("\n--- LaTeX Table ---")
print(summary.to_latex())

# TABEL 2: Performanță pe categorii de mărime
print("\n=== TABEL 2: Performance by Size Category ===\n")
size_table = df[df['time_ms'] > 0].pivot_table(
    values='time_ms',
    index='size_category',
    columns='algorithm',
    aggfunc='mean'
).round(2)

# Redenumește coloanele
size_table.columns = [c.replace('_', ' ').title() for c in size_table.columns]

print(size_table.to_string())
print("\n--- LaTeX Table ---")
print(size_table.to_latex())

# TABEL 3: Număr de timeout-uri
print("\n=== TABEL 3: Timeout Analysis ===\n")
timeout_analysis = df.groupby('algorithm').agg({
    'time_ms': lambda x: (x == 0).sum()  # Contorizează timeout-urile
}).rename(columns={'time_ms': 'Timeouts'})

timeout_analysis['Total Tests'] = df.groupby('algorithm').size()
timeout_analysis['Success Rate'] = (
    (timeout_analysis['Total Tests'] - timeout_analysis['Timeouts']) / 
    timeout_analysis['Total Tests'] * 100
).round(2).astype(str) + '%'

print(timeout_analysis.to_string())
print("\n--- LaTeX Table ---")
print(timeout_analysis.to_latex())

# TABEL 4: Best/Worst case per algorithm
print("\n=== TABEL 4: Best and Worst Case Performance ===\n")
best_worst = []
for algo in df['algorithm'].unique():
    data = df[(df['algorithm'] == algo) & (df['time_ms'] > 0)]
    if len(data) > 0:
        best_case = data.loc[data['time_ms'].idxmin()]
        worst_case = data.loc[data['time_ms'].idxmax()]
        best_worst.append({
            'Algorithm': algo.replace('_', ' ').title(),
            'Best Time (ms)': f"{best_case['time_ms']:.2f}",
            'Best N': int(best_case['n']),
            'Worst Time (ms)': f"{worst_case['time_ms']:.2f}",
            'Worst N': int(worst_case['n'])
        })

best_worst_df = pd.DataFrame(best_worst)
print(best_worst_df.to_string(index=False))
print("\n--- LaTeX Table ---")
print(best_worst_df.to_latex(index=False))

# ==============================================================================
# STATISTICI BONUS
# ==============================================================================
print("\n" + "="*80)
print("📊 BONUS STATISTICS")
print("="*80)

# Câte teste au găsit soluția exactă (error = 0)?
exact_solutions = df[df['error_ratio'] == 0].groupby('algorithm').size()
print("\n=== Tests with Exact Solution (Error = 0) ===")
print(exact_solutions)

# Care algoritm e cel mai consistent? (std deviation mic)
consistency = df[df['time_ms'] > 0].groupby('algorithm')['time_ms'].std().sort_values()
print("\n=== Most Consistent Algorithm (Lowest Std Dev) ===")
print(consistency)

# Rata medie de succes greedy pe diferite range-uri de N
print("\n=== Greedy Success Rate by N Range ===")
greedy_success = df[df['algorithm'] == 'greedy_random'].copy()
greedy_success['n_range'] = pd.cut(greedy_success['n'], 
                                    bins=[0, 50, 500, 5000, 11000],
                                    labels=['Tiny (<50)', 'Small (50-500)', 
                                            'Medium (500-5000)', 'Large (>5000)'])
success_by_range = greedy_success.groupby('n_range')['error_ratio'].agg(['mean', 'std'])
success_by_range['mean'] = (success_by_range['mean'] * 100).round(2)
success_by_range['std'] = (success_by_range['std'] * 100).round(2)
print(success_by_range)

print("\n" + "="*80)
print("✅ ALL VISUALIZATIONS AND TABLES GENERATED SUCCESSFULLY!")
print("="*80)
print("\n📁 Check the 'plots/' directory for all images")
print("📋 Copy the LaTeX tables above into your report")