# Runtime error: division by zero (type-checks fine; fails at run time).
# expect ast: (let a 10 (/ a (- a 10)))
# expect check: OK
# expect static: RUNTIME ERROR: division by zero
# expect dynamic: RUNTIME ERROR: division by zero
let a = 10 in
a / (a - 10)
