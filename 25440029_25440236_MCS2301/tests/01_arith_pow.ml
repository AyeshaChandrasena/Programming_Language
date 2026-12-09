# Left-associative ^ (2^3^2 = (2^3)^2 = 64) and truncating division toward zero.
# expect ast: (let a (^ (^ 2 3) 2) (let b (/ (- 0 a) 7) b))
# expect check: OK
# expect static: -9
# expect dynamic: -9
let a = 2 ^ 3 ^ 2 in
let b = (0 - a) / 7 in
b
