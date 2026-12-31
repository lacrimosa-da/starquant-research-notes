# SPDX-License-Identifier: MIT
# Original synthetic examples; no data access.
from fractions import Fraction
from itertools import permutations

# Exchangeable ordered distinct draws from a finite set: the no-ties analogue.
values = [-4, -2, -1, 1, 3]
pairs = list(permutations(values, 2))
rises = [(x, y) for x, y in pairs if x > y]
requires_expiry = [(x, y) for x, y in rises if x <= 0]
joint_negative = [(x, y) for x, y in pairs if x <= 0 and y <= 0]
assert Fraction(len(requires_expiry), len(rises)) == Fraction(len(joint_negative), len(pairs)) == Fraction(3, 10)
# Continuous IID zero-mean skewed mixture: P(X<=0)^2, not 1/4.
p = Fraction(3, 5)
assert p * Fraction(-3, 2) + (1-p) * Fraction(9, 4) == 0
assert p*p == Fraction(9, 25)
old = {'A': 10, 'B': 9, 'C': 8}
new = dict(old, A=old['A']+0-4)
assert max(old, key=old.get) == 'A' and max(new, key=new.get) == 'B' and old['B'] == new['B']
print('PASS: exchangeability 30%; continuous mixture 36%; unchanged peer rises in rank')
