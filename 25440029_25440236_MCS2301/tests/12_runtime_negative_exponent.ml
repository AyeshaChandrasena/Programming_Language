# Runtime error: negative exponent (type-checks fine; fails at run time).
# expect ast: (let n (- 0 2) (^ 3 n))
# expect check: OK
# expect static: RUNTIME ERROR: negative exponent
# expect dynamic: RUNTIME ERROR: negative exponent
let n = 0 - 2 in
3 ^ n
