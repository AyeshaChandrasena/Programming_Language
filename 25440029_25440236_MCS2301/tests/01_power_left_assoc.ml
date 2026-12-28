# Test sentence 1: ^ is left-associative (d1 = 9), so 2 ^ 3 ^ 2 is 64
# expect ast: (- (- (^ (^ 2 3) 2) 4) (* 1 9))
# expect check: OK
# expect static: 51
# expect dynamic: 51
2 ^ 3 ^ 2 - 4 - 1 * 9
