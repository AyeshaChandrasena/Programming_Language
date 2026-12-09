# Construct A (<=, !=) alongside the core <, ==.
# expect ast: (let x 5 (let y 10 (and (and (and (<= x y) (!= x y)) (not (== x y))) (< y 15))))
# expect check: OK
# expect static: true
# expect dynamic: true
let x = 5 in
let y = 10 in
(x <= y) and (x != y) and not (x == y) and (y < 15)
