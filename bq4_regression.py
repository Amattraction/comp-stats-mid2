# bq4_regression.py
import numpy as np

x = np.array([1,2,3,4,5,6,7,8])
y = np.array([2,4,5,4,5,7,8,9])

# correlation
corr = np.corrcoef(x,y)[0,1]

# regression y = a + b x
b = np.cov(x,y, ddof=0)[0,1] / np.var(x)   # slope
a = y.mean() - b*x.mean()

print("Correlation coefficient:", corr)
print("Regression line: y = {:.3f} + {:.4f} x".format(a,b))
