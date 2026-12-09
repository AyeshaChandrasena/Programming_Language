# Task 4.4 (1/2): x is rebound after addx is defined; static sees x=1 (definition site), dynamic sees x=100 (call site).
# expect ast: (let x 1 (fun addx n (+ n x) (let x 100 (call addx 5))))
# expect check: OK
# expect static: 6
# expect dynamic: 105
let x = 1 in
let fun addx(n) = n + x in
let x = 100 in
addx(5)
