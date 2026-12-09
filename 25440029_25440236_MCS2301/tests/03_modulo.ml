# Construct B (%): result takes the sign of the left operand.
# expect ast: (let a (- 0 17) (% a 5))
# expect check: OK
# expect static: -2
# expect dynamic: -2
let a = 0 - 17 in
a % 5
