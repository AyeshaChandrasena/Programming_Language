# The last x is outside the let, so it is undeclared
# expect ast: (+ (let x 1 x) x)
# expect check: TYPE ERROR: undeclared variable 'x'
(let x = 1 in x) + x
