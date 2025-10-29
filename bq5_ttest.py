# bq5_ttest.py
import math
x1 = [78,75,80,72,74,76]  # class A
x2 = [70,68,69,71,72,67]  # class B

n1,len1 = len(x1), len(x1)
n2,len2 = len(x2), len(x2)
mean1 = sum(x1)/n1
mean2 = sum(x2)/n2
s1 = math.sqrt(sum((xi-mean1)**2 for xi in x1)/(n1-1))
s2 = math.sqrt(sum((xi-mean2)**2 for xi in x2)/(n2-1))

# pooled t-test (equal variances assumption)
sp2 = ((n1-1)*s1**2 + (n2-1)*s2**2)/(n1 + n2 -2)
se = math.sqrt(sp2*(1/n1 + 1/n2))
t_stat = (mean1 - mean2)/se

print("mean1", mean1, "mean2", mean2)
print("s1", s1, "s2", s2)
print("t-statistic:", t_stat)
# compare to t-critical from tables for df = n1+n2-2
