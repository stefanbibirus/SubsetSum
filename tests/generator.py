import random
import os

random.seed(42)

def gen_test(id, n, maxv, ttype, fname, desc):
    vals = []
    for _ in range(n):
        if random.random()<0.7:
            vals.append(random.randint(1, maxv))
        else:
            vals.append(random.randint(-maxv//2, -1))
    
    if ttype=='exact':
        size = random.randint(max(1,n//4), max(2,n//2))
        idx = random.sample(range(n), size)
        target = sum(vals[i] for i in idx)
        diff = "EXACT"
    elif ttype=='close':
        total = sum(v for v in vals if v>0)
        target = total//2 + random.randint(-maxv//10, maxv//10)
        diff = "CLOSE"
    elif ttype=='hard':
        total = sum(abs(v) for v in vals)
        target = random.randint(-total//2, total//2)
        diff = "HARD"
    else:
        total = sum(abs(v) for v in vals)
        target = total + random.randint(10000,100000)
        diff = "IMPOSSIBLE"
    
    os.makedirs(os.path.dirname(fname), exist_ok=True)
    with open(fname,'w') as f:
        f.write(f"{n} {target}\n")
        for v in vals:
            f.write(f"{v}\n")
    
    print(f"Generated: {fname}  N={n} Target={target} Type={diff}")
    return id,n,target,diff,desc

# CREATE TESTS

tests = []
cnt = 0

for cat in ['tiny','small','medium','large']:
    os.makedirs(f"tests/{cat}", exist_ok=True)

# tiny
for n in range(15,20):
    for ttype, descs in [('exact','solution'),('close','near'),('hard','hard')]:
        desc=f"Tiny N={n} {descs}"
        tests.append(gen_test(f"t{cnt:02d}", n, 1000, ttype, f"tests/tiny/t{cnt:02d}_{ttype}_n{n}.txt", desc))
        cnt+=1

# small
for n in [21,23,25,27,30]:
    for ttype, descs in [('exact','solution'),('close','near'),('hard','hard')]:
        desc=f"Small N={n} {descs}"
        tests.append(gen_test(f"t{cnt:02d}", n, 10000, ttype, f"tests/small/t{cnt:02d}_{ttype}_n{n}.txt", desc))
        cnt+=1

# medium
for n in [35,50,65,80,100]:
    for ttype, descs in [('exact','solution'),('close','near'),('hard','hard')]:
        desc=f"Medium N={n} {descs}"
        tests.append(gen_test(f"t{cnt:02d}", n, 50000, ttype, f"tests/medium/t{cnt:02d}_{ttype}_n{n}.txt", desc))
        cnt+=1

# large
sizes=[100,500,1000,2000,5000,10000]
ttypes=['exact','close','hard','impossible']

for i,n in enumerate(sizes):
    ttype=ttypes[i%len(ttypes)]
    desc=f"Large N={n} {ttype}"
    tests.append(gen_test(f"t{cnt:02d}", n, 100000, ttype, f"tests/large/t{cnt:02d}_{ttype}_n{n}.txt", desc))
    cnt+=1

while cnt<55:
    n=random.choice([1500,3000,7000])
    ttype=random.choice(['close','hard'])
    desc=f"Large random N={n}"
    tests.append(gen_test(f"t{cnt:02d}", n, 100000, ttype, f"tests/large/t{cnt:02d}_{ttype}_n{n}.txt", desc))
    cnt+=1
