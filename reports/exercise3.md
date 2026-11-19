# Bug reports for exercise3.py

Line: 13  
Problem: The function `percent` divides by `total` without checking if `total` is zero, which would cause a division by zero error when `total == 0`. The docstring explicitly states that "if total is 0, the result is 0", but the current code does not handle this case.  
Example: percent(5, 0) raises ZeroDivisionError, but expected to return 0.  
Fix: if total == 0:  
        return 0  
    else:  
        return part / total * 100

Line: 8  
Problem: The function `first_word` returns `text.split()[0]`, which will raise an `IndexError` if the list of words is empty (i.e., when `text` is empty or contains only whitespace). The docstring states that it should return an empty string `""` if the text is empty, but the current code fails for empty or whitespace-only strings.  
Example: first_word("  ") returns '' (empty string) due to split() returning [''], so [0] is valid, but if text is "", split() returns [], and accessing [0] raises IndexError.  
Fix: return text.strip().split()[0] if text.strip().split() else ""

Line: 3  
Problem: The function `average` divides the sum by `len(numbers)`, which will raise a `ZeroDivisionError` when the input list is empty. The docstring states that an empty list has an average of 0, but the current code does not handle this case.  
Example: average([]) raises ZeroDivisionError, but expected to return 0.  
Fix: if len(numbers) == 0:  
        return 0  
    else:  
        return sum(numbers) / len(numbers)
