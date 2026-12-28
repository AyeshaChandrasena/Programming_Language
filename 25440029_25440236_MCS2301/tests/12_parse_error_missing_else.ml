# Every if needs an else; the parser finds ) instead
# expect ast: PARSE ERROR at 4:19: expected else
let x = 5 in
(if x < 9 then x*2) + 1
