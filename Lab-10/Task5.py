"""
nums = [i for i in range(1,1000000)]
squares=[]
for n in nums:
    squares.append(n**2)
print(len(squares))    
"""
import time
start_time = time.time()
nums = [i for i in range(1,1000000)]
squares = []
for n in nums:
    squares.append(n**2)
print(len(squares))
end_time = time.time()
print(f"Time taken to run the code: {end_time - start_time:.4f} seconds")

