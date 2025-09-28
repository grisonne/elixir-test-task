# ELIXIR task
# sequence and means calculation tasks
# Felix Margadant 28.9.2025

# number of possible sequences 
N=10000000
# and the full paths of all four files
# these need to be adjusted to your environment
patha="C://Users//felix//Documents//testfile_a.s"
pathb="C://Users//felix//Documents//testfile_b.s"
pathX="C://Users//felix//Documents//testfile_a.f"
pathY="C://Users//felix//Documents//testfile_b.f"

# arrays that hold start and stop positions for the a and the b sequence
a=[]
b=[]
# open a.s file read only
with open(patha,"r") as f:
	# text read each line
	for line in f:
		# break each line into text that holds a numner
		line=line.split()
		if line:
			# cast the text numbers to integers
			line=[int(i) for i in line]
			a.append(line)

# total segment count for a in ca
ca=0;
for l in a:
	ca+=(l[1]-l[0])
print "total sequence length in a:",ca

# create a truth map for which indices are part of the sequences
seq_a=[False]*N;
for l in a:
	for i in range(l[0],l[1]): # mark all values in a sequence as true
		seq_a[i]=True

# same for the b sequence
with open(pathb,"r") as f:
	# text read each line
	for line in f:
		# break each line into text that holds a numner
		line=line.split()
		if line:
			# cast the text numbers to integers
			line=[int(i) for i in line]
			b.append(line)

# total segment count for b in cb
cb=0;
for l in b:
	cb+=(l[1]-l[0])
print "total sequence length in b:",cb

# truth map b
seq_b=[False]*N;
for l in b:
	for i in range(l[0],l[1]): # mark all values in a sequence as true
		seq_b[i]=True
	
	
# count the overlap	
co=0
for i in range(N):
	if seq_a[i] and seq_b[i]: # increment, if the same index is used in both sequences
		co+=1
print "total overlap:",co,"positions"


# FUNCTION PART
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
			
# segment indices range from 0 to 10 000 000 - 1, exactly like the array indices in Python, so no index adjustment is needed
# count only the values from X to the mean that have a matching index in the corresponding sequence
# X and a first
Xmean=0.0
for i in range(N):
	if seq_a[i]:
		Xmean+=X[i]
Xmean=Xmean/ca

# Y and b second
Ymean=0.0
for i in range(N):
	if seq_b[i]:
		Ymean+=Y[i]
Ymean=Ymean/cb

print "Mean of sequence a (X)", Xmean
print "Mean of sequence b (Y)", Ymean






