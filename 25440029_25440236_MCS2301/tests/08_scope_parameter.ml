# Scoping 2: the caller's parameter has the same name as a free variable of
# the function it calls.
# Static: excess uses the outer limit = 5: 8 - 5
# Dynamic: excess uses the parameter limit = 20 of report, and 8 <= 20
# expect ast: (let limit 5 (fun excess n (if (<= n limit) 0 (- n limit)) (fun report limit (call excess 8) (call report 20))))
# expect check: OK
# expect static: 3
# expect dynamic: 0
let limit = 5 in
let fun excess(n) = if n <= limit then 0 else n - limit in
let fun report(limit) = excess(8) in
report(20)
