# != also accepts two booleans
# expect ast: (let even (== (% 10 2) 0) (let small (<= 10 5) (!= even small)))
# expect check: OK
# expect static: true
# expect dynamic: true
let even = 10 % 2 == 0 in
let small = 10 <= 5 in
even != small
