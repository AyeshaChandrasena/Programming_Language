# Type-correct, but divides by zero when run
# expect ast: (let total 10 (let count 0 (/ total count)))
# expect check: OK
# expect static: RUNTIME ERROR: division by zero
# expect dynamic: RUNTIME ERROR: division by zero
let total = 10 in
let count = 0 in
total / count
