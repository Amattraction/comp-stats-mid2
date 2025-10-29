# bq2_variance.py
data = [12, 15, 12, 20, 18, 15, 15, 30]
n = len(data)
mean = sum(data)/n
sq_diffs = [(x-mean)**2 for x in data]
variance = sum(sq_diffs)/n        # population variance; use (n-1) for sample variance
std_dev = variance**0.5

print("Mean:", mean)
print("Squared differences:", sq_diffs)
print("Variance:", variance)
print("Standard deviation:", std_dev)
print("Range:", max(data)-min(data))
