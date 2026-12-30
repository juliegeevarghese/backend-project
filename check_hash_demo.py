from werkzeug.security import check_password_hash

stored_hash = "scrypt:32768:8:1$u0EKh905KLYk8rWU$c5b41eaca62ed5238aaec066aac8d4829b6c4c2257a1040046000a7cb7ba0ed960733009bfc6cabc03aa43f6368c5e10054b04b47ac8b655d242d4742ffb9654"

result = check_password_hash(stored_hash, "the-correct-password")
print (result)

result = check_password_hash(stored_hash, "the-wrong-password") 
print(result)