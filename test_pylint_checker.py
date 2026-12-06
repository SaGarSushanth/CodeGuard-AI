
from pylint_checker import check_code_quality

sample_code = """
import math

def calculate():
    unused_variable = 100
    number = 10
    print(number)

calculate()
"""

result = check_code_quality(sample_code)

print(result)