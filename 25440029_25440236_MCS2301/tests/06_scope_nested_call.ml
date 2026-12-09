# Task 4.4 (2/2): wrapper shadows y before calling twice; static keeps twice's own y=2, dynamic picks up wrapper's y=1000.
# expect ast: (let y 2 (fun twice n (* n y) (fun wrapper n (let y 1000 (call twice n)) (call wrapper 3))))
# expect check: OK
# expect static: 6
# expect dynamic: 3000
let y = 2 in
let fun twice(n) = n * y in
let fun wrapper(n) = let y = 1000 in twice(n) in
wrapper(3)
