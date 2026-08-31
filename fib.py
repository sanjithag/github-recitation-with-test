
"""
Fibonacci number generator
When given a position, the function returns the fibonacci at that position in the sequence.
The zeroth number in the fibonacci sequence is 0. The first number is 1
Negative numbers should return None
"""
def fibonacci(position):
  if position == 1 or position == 2:
      return 1
  a, b = 1, 1
  for _ in range(position - 2):
      a, b = b, a + b
  return b




