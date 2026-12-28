# Counts the leap years among 2024, 1900 and 2000 (1900 is not one)
# expect ast: (fun leap y (if (or (and (== (% y 4) 0) (!= (% y 100) 0)) (== (% y 400) 0)) 1 0) (+ (+ (call leap 2024) (call leap 1900)) (call leap 2000)))
# expect check: OK
# expect static: 2
# expect dynamic: 2
let fun leap(y) =
  if y % 4 == 0 and y % 100 != 0 or y % 400 == 0 then 1 else 0 in
leap(2024) + leap(1900) + leap(2000)
