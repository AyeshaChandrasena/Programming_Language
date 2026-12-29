# Scoping 1: discount is redefined between the definition and the call.
# Static: price uses discount = 10, from its definition: 200 - 20
# Dynamic: price uses discount = 50, from the call: 200 - 100
# expect ast: (let discount 10 (fun price p (- p (/ (* p discount) 100)) (let discount 50 (call price 200))))
# expect check: OK
# expect static: 180
# expect dynamic: 100
let discount = 10 in
let fun price(p) = p - p * discount / 100 in
let discount = 50 in
price(200)
