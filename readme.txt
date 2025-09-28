The output of the Python code should be:
total sequence length in a: 3979777
total sequence length in b: 133017
total overlap: 45983 positions

Mean of sequence a (X) 3.26931254178
Mean of sequence b (Y) 3.06813116489


The testcode that reads all values and calculates means and the Perason coefficient should yield:
the means of the X and Y sequence over all values 3.2577253536 3.40346701623
Pearson over all values -0.0155507274754


I was able avoid all libraries including numpy and Math - which I would normally not try to avoid and got a minimalist code.
No error handling is included as this is not part of the task and would reasonably include libraries.
I hope this is in order.

The text file with the overlap position is in overlap.txt
