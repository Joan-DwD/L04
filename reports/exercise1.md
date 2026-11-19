# Bug reports for exercise1.py

Line: 3  
Problem: The function `is_even` returns `True` when `n % 2 == 1`, which is true for odd numbers, not even numbers. It should return `True` when the number is even, i.e., when `n % 2 == 0`.  
Example: is_even(4) returns False, but 4 is even.  
Fix: return n % 2 == 0

Line: 8  
Problem: The function `rectangle_area` returns the sum of width and height, but the area of a rectangle should be width multiplied by height.  
Example: rectangle_area(3, 4) returns 7, but the correct area is 12.  
Fix: return width * height

Line: 12  
Problem: The function `double` returns `n + 2`, but the docstring says "twice the number n", which means it should return `n * 2`.  
Example: double(5) returns 7, but twice 5 is 10.  
Fix: return n * 2
