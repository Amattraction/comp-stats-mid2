# bq3_dice.py
import random
N = 10000
count7 = 0
for _ in range(N):
    s = random.randint(1,6) + random.randint(1,6)
    if s == 7:
        count7 += 1
est_prob = count7 / N
theoretical = 6/36  # 1/6
print("Simulated P(sum=7):", est_prob)
print("Theoretical P(sum=7):", theoretical)
