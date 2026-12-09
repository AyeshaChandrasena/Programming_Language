# Function definition and composition (non-recursive, one int param).
# expect ast: (fun square n (* n n) (fun addOne n (+ n 1) (call addOne (call square 4))))
# expect check: OK
# expect static: 17
# expect dynamic: 17
let fun square(n) = n * n in
let fun addOne(n) = n + 1 in
addOne(square(4))
