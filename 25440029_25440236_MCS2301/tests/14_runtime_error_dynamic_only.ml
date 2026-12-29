# The checker assumes static scoping, where bonus is 1. Under dynamic scoping
# bonus is true at the call, so + fails at run time.
# expect ast: (let bonus 1 (fun add x (+ x bonus) (let bonus true (call add 4))))
# expect check: OK
# expect static: 5
# expect dynamic: RUNTIME ERROR
let bonus = 1 in
let fun add(x) = x + bonus in
let bonus = true in
add(4)
