# bq1_stats.py
from collections import Counter
import statistics as stats

data = [12, 15, 12, 20, 18, 15, 15, 30]            # example dataset
weights = [1, 2, 1, 1, 1, 2, 1, 1]                 # example weights for weighted mean

mean = sum(data)/len(data)
median = stats.median(data)
try:
    mode = stats.mode(data)
except:
    mode = Counter(data).most_common()  # if multimodal, show counts

weighted_mean = sum(x*w for x,w in zip(data,weights))/sum(weights)

print("Data:", data)
print("Mean:", mean)
print("Median:", median)
print("Mode:", mode)
print("Weighted mean:", weighted_mean)
