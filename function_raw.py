# FUNCTION TASK
# read 10M float values into two arrays and calcuclate raw mean values and cross correllation 
N=10000000

# paths to test files
pathX="C://Users//felix//Documents//testfile_a.f"
pathY="C://Users//felix//Documents//testfile_b.f"

# read the a(X) and b(Y) sequence into two floating point arrays
X=[]
Y=[]
with open(pathX,"r") as f:
	for line in f:
		if line:
			X.append(float(line.strip()))
			
with open(pathY,"r") as f:
	for line in f:
		if line:
			Y.append(float(line.strip()))

Xmean=0.0
for x in X:
	Xmean+=x
Xmean=Xmean/N
Ymean=0.0
for y in Y:
	Ymean+=y
Ymean=Ymean/N	

print "the means of the X and Y sequence over all values",Xmean, Ymean

covar=0.0
xvar=0.0
yvar=0.0
for i in range(N):
	covar+=(X[i]-Xmean)*(Y[i]-Ymean)
	xvar+=(X[i]-Xmean)*(X[i]-Xmean)
	yvar+=(Y[i]-Ymean)*(Y[i]-Ymean)
r=covar/((xvar*yvar)**0.5) # avoid using the Math library, use power of 1/2 instead of square root
#print covar,xvar,yvar
print "Pearson over all values",r
