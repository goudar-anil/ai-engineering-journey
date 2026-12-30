
'''
NumPy array : it is a collection of numerical values
'''
import numpy as np
pages = np.array([10, 20, 30, 40])
print(pages)
print(type(pages))

'''
[10 20 30 40]
<class 'numpy.ndarray'> - nd means n dimensional and can be 1, 2, 3...
2D array
np.array([
    [1, 2, 3]
    [4, 5, 6]
])
'''

'''
Vectorization: process of doing operation on array elements without using loop
NumPy performs numerical operations using optimized native code, 
often making large numerical workloads much faster than ordinary Python loops.
'''
squared_pages = pages * 2
print(squared_pages)
'''
[20, 40, 60, 80]
'''


'''
pages = [10, 20, 30, 40]
1. Calculate the processing cost of each document at ₹5 per page.
2. Calculate the total processing cost.
3. Calculate the average number of pages.
4. Add 5 extra processing pages to every document using NumPy, without a loop.
'''
np_pages = np.array([10, 20, 30, 40])
processing_cost = np_pages * 5
print(f"Processing cost array:  {processing_cost}")
print(f"Total cost: {np.sum(processing_cost)}")
print(f"Average Pages: {np.mean(np_pages)}")
print(f"Extra pages added: {np_pages + 5}")


embeddings = np.array([
    [0.1, 0.2, 0.3],
    [0.4, 0.5, 0.6],
    [0.7, 0.8, 0.9]
])

'''
Find:
1. Number of dimensions using .ndim.
2. Shape using .shape.
3. Number of elements using .size.
4. Calculate the sum of each row using np.sum() with the appropriate axis.
'''
print(f"Number of dimensions: {embeddings.ndim}")
print(f"Shape: {embeddings.shape}")
print(f"Number of elements: {embeddings.size}")
print(f"sum of each row: {np.sum(embeddings, axis=0)}")


A = np.array([
    [1, 2],
    [3, 4]
])

B = np.array([
    [5, 6],
    [7, 8]
])

print(A+B)
print(A*B)
print(A@B)


embeddings = np.array([
    [0.1, 0.2, 0.3],
    [0.4, 0.5, 0.6],
    [0.7, 0.8, 0.9]
])

weights = np.array([2, 3, 4])

'''
Tasks:
1. Multiply every embedding element by 2.
2. Calculate the dot product of each embedding row with weights.
3. Calculate the average of all embedding values.
4. Print the shape of the resulting dot-product array.
'''
print(f"1. {embeddings * 2}")
print(f"2. {embeddings @ weights}")
print(f"3. {np.mean(embeddings)}")
print(f"4. {np.array(embeddings @ weights).shape}")