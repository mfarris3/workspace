from pkg.calculator import Calculator
calc = Calculator()
result = calc.evaluate('3 + 7 * 2')
print(f'3 + 7 * 2 = {result}')
assert result == 17, f'Expected 17, got {result}'
print('Bug fixed!')